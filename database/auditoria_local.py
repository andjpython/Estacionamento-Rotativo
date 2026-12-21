"""Auditoria local de leitura. Executar da raiz do projeto: python -B -m database.auditoria_local"""
import json
import re
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
import sys



ROOT = Path(__file__).resolve().parents[1]


def auditar(conn):
    def rows(sql):
        return conn.execute(sql).fetchall()

    def scalar(sql):
        return rows(sql)[0][0]

    print("Instante SQL", scalar("SELECT CONVERT(varchar(40),SYSDATETIMEOFFSET(),127)"))
    tables = {t for t, in rows("SELECT SCHEMA_NAME(schema_id)+'.'+name FROM sys.tables WHERE is_ms_shipped=0")}
    ddl = (ROOT / 'database/init.sql').read_text(encoding='utf-8')
    expected = set(re.findall(r'CREATE TABLE ([\w.]+)', ddl, re.I))
    print("Tabelas ausentes/adicionais", len(expected-tables), len(tables-expected))
    for t in sorted(tables & expected):
        print(t, scalar("SELECT COUNT_BIG(*) FROM "+t))
    for view in ('foreign_keys','check_constraints'):
        print(view,rows("SELECT COUNT(*),SUM(IIF(is_disabled=1 OR is_not_trusted=1,1,0)) FROM sys."+view))
    print("indices, PK, desativados",rows("""SELECT COUNT(*),SUM(CONVERT(int,is_primary_key)),
      SUM(CONVERT(int,is_disabled)) FROM sys.indexes WHERE index_id>0 AND object_id IN
      (SELECT object_id FROM sys.tables WHERE is_ms_shipped=0)"""))
    for label, sql in {
        'grupos CPF duplicado': 'SELECT cpf FROM dbo.moradores GROUP BY cpf HAVING COUNT(*)>1',
        'matricula duplicada': 'SELECT matricula FROM dbo.funcionarios GROUP BY matricula HAVING COUNT(*)>1',
        'morador sem unidade': "SELECT id FROM dbo.moradores WHERE NULLIF(TRIM(bloco),'') IS NULL OR NULLIF(TRIM(apartamento),'') IS NULL",
        'morador sem veiculo ativo': 'SELECT id FROM dbo.moradores m WHERE NOT EXISTS (SELECT 1 FROM dbo.veiculos v WHERE v.morador_id=m.id AND v.ativo=1)',
        'placa externa ativa duplicada': 'SELECT placa FROM dbo.acessos_externos WHERE saida IS NULL GROUP BY placa HAVING COUNT(*)>1',
        'acesso externo cronologia invalida': 'SELECT id FROM dbo.acessos_externos WHERE saida<entrada OR entrada>SYSDATETIMEOFFSET()',
        'historico detalhes invalidos': 'SELECT id FROM dbo.historico WHERE detalhes IS NOT NULL AND ISJSON(detalhes)=0',
        'historico sem vinculo de funcionario': 'SELECT id FROM dbo.historico WHERE funcionario_id IS NULL',
        'eventos repetidos por chave parcial': 'SELECT acao FROM dbo.historico GROUP BY acao,placa,matricula,data_evento HAVING COUNT(*)>1',
        'supervisor ativo sem conta': """SELECT f.id FROM dbo.funcionarios f WHERE ativo=1 AND perfil='SUPERVISOR'
          AND NOT EXISTS(SELECT 1 FROM rotativo.users u WHERE u.funcionario_id=f.id AND u.ativo=1)""",
        'master ativo': "SELECT id FROM rotativo.users WHERE ativo=1 AND role='MASTER'",
        'intervalos sobrepostos': """SELECT a.id FROM dbo.ocupacoes a JOIN dbo.ocupacoes b ON a.id<b.id
         AND (a.vaga_id=b.vaga_id OR a.veiculo_id=b.veiculo_id)
         AND (a.saida IS NULL OR b.entrada<a.saida) AND (b.saida IS NULL OR a.entrada<b.saida)"""
    }.items():
        print(label,scalar("SELECT COUNT_BIG(*) FROM ("+sql+") x"))
    link = """ FROM dbo.ocupacoes o JOIN dbo.veiculos v ON v.id=o.veiculo_id
    JOIN dbo.moradores m ON m.id=v.morador_id JOIN dbo.vagas g ON g.id=o.vaga_id
    JOIN dbo.tipos_vaga t ON t.id=g.tipo_vaga_id JOIN dbo.status_registro s ON s.id=o.status_id """
    for field in ['o.vaga_id','o.veiculo_id','m.cpf','m.bloco,m.apartamento']:
        print("duplicidade ativa",field,len(rows('SELECT COUNT(*)'+link+'WHERE o.saida IS NULL GROUP BY '+field+' HAVING COUNT(*)>1')))
    for key, condition in {
        'prazo excedido': 'o.saida IS NULL AND DATEADD(hour,72,o.entrada)<SYSDATETIMEOFFSET()',
        'cronologia': 'o.entrada>SYSDATETIMEOFFSET() OR o.saida<o.entrada',
        'status': "(o.saida IS NULL AND s.codigo<>'ativo') OR (o.saida IS NOT NULL AND s.codigo='ativo')",
        'incompativel': """o.saida IS NULL AND (g.ativa=0 OR v.ativo=0 OR (t.codigo='pne' AND m.direito_pne=0)
          OR (t.codigo='moto' AND v.tipo_veiculo<>'moto') OR (t.codigo<>'moto' AND v.tipo_veiculo='moto'))""",
        'sem operador': 'o.funcionario_id IS NULL AND o.funcionario_entrada_id IS NULL'
    }.items():
        print(key,scalar("SELECT COUNT(*)"+link+"WHERE "+condition))
    print('CPF invalido',sum(not validar_cpf(x) for x, in rows('SELECT cpf FROM dbo.moradores')))
    plates = [normalizar_placa(x) for x, in rows('SELECT placa FROM dbo.veiculos')]
    print('placas invalidas, repetidas',sum(not validar_placa(x) for x in plates),len(plates)-len(set(plates)))
    cur = conn.cursor()
    cars, spaces, events, staff, external = [fn(cur) for fn in
        (repo._load_veiculos,repo._load_vagas,repo._load_historico,repo._load_funcionarios,repo._load_acessos)]
    print('vagas por categoria e ocupacao',Counter((v['tipo'],v['ocupada']) for v in spaces))
    print('numeracao divergente',len({v['numero'] for v in spaces} ^ set(range(1,46))))
    def file(name):
        return json.loads((ROOT/'dados'/(name+'.json')).read_text(encoding='utf-8-sig'))
    def compare(name,db,fields):
        def bag(items):
            return Counter(tuple(str(x.get(k) or '').strip() for k in fields) for x in items)
        a,b=bag(db),bag(file(name))
        print(name,'somente SQL / somente arquivo',sum((a-b).values()),sum((b-a).values()))
    compare('veiculos',cars,['placa','cpf','nome_morador','modelo','bloco','apartamento','tipo_veiculo','direito_pne'])
    compare('vagas',spaces,['numero','tipo','ocupada','veiculo'])
    compare('funcionarios',staff,['matricula','nome'])
    compare('historico',events,['acao','placa','matricula'])
    compare('acessos_externos',external,['placa','entrada','saida'])
    identities=defaultdict(set)
    for v in file('veiculos'):
        identities[v['cpf']].add((v['nome_morador'],v['bloco'],v['apartamento'],v.get('direito_pne')))
    print('CPF com dados divergentes no arquivo',sum(len(v)>1 for v in identities.values()))
    raw=Counter((act,json.dumps(json.loads(d or '{}'),sort_keys=True)) for act,d in rows('SELECT acao,detalhes FROM dbo.historico'))
    old=Counter((x.pop('acao'),json.dumps(x,sort_keys=True)) for x in file('historico'))
    print('historico acao e detalhes coincidentes',sum((raw & old).values()))
    print('chaves de data historico',Counter(tuple(k for k in x if k.startswith('data') or k=='entrada') for x in file('historico')))
    for v in spaces:
        if v['ocupada']:
            original=next((r for r in file('vagas') if r['numero']==v['numero']),{})
            print('vaga ocupada',v['tipo'],'mesmo instante',repo.parse_datetime(v['entrada'])==repo.parse_datetime(original.get('entrada')))
    print('horario historico divergente',sum(1 for dt,d in rows('SELECT CONVERT(varchar(40),data_evento,127),detalhes FROM dbo.historico')
       if (x:=json.loads(d or '{}')) and (value:=x.get('data') or x.get('data_saida') or x.get('entrada')) and repo.parse_datetime(dt)!=repo.parse_datetime(value)))


    print("Comparacao dos eventos de entrada com ocupacoes abertas (pares, numeros divergentes)",
          rows("""SELECT COUNT(*),SUM(IIF(g.numero<>TRY_CONVERT(int,JSON_VALUE(h.detalhes,'$.vaga')),1,0))
          FROM dbo.ocupacoes o JOIN dbo.veiculos v ON v.id=o.veiculo_id
          JOIN dbo.vagas g ON g.id=o.vaga_id JOIN dbo.historico h ON h.placa=v.placa
          AND h.acao='entrada_veiculo' AND ABS(DATEDIFF(second,h.data_evento,o.entrada))<2
          WHERE o.saida IS NULL"""))
    print("Diferenca em segundos por faixa de minuto", Counter(
        round((repo.parse_datetime(dt)-repo.parse_datetime(value)).total_seconds()/60)*60
        for dt,d in rows("SELECT CONVERT(varchar(40),data_evento,127),detalhes FROM dbo.historico")
        if (obj:=json.loads(d or '{}')) and (value:=obj.get('data') or obj.get('data_saida') or obj.get('entrada'))
        and repo.parse_datetime(value) and repo.parse_datetime(value).tzinfo))
    example=datetime.fromisoformat("2026-01-01T14:00:00-03:00")
    for param in (example,example.isoformat()):
        print(type(param).__name__,conn.execute(
            "SELECT CONVERT(varchar(40),CAST(? AS datetimeoffset(0)),127)",param).fetchone()[0])


def medir(conn):
    from time import perf_counter
    from statistics import median

    def completa():
        cur=conn.cursor()
        dados=[fn(cur) for fn in (repo._load_veiculos,repo._load_vagas,repo._load_historico,
                                  repo._load_funcionarios,repo._load_acessos)]
        return Counter(v['tipo'] for v in dados[1] if not v['ocupada'])

    def resumo():
        return dict(tuple(r) for r in conn.execute("""
           SELECT t.codigo,COUNT(*) FROM dbo.vagas g
           JOIN dbo.tipos_vaga t ON t.id=g.tipo_vaga_id
           WHERE g.ativa=1 AND NOT EXISTS
           (SELECT 1 FROM dbo.ocupacoes o WHERE o.vaga_id=g.id AND o.saida IS NULL)
           GROUP BY t.codigo"""))

    if completa()!=resumo():
        raise RuntimeError("Divergência de disponibilidade. Verifique se houve alteração simultânea.")
    for fn in (completa,resumo):
        amostra=[]
        for _ in range(30):
            inicio=perf_counter()
            fn()
            amostra.append((perf_counter()-inicio)*1000)
        print(fn.__name__,"mediana e p95 (ms)",round(median(amostra),3),round(sorted(amostra)[28],3))


def checar(conn):
    for comando in ("DBCC CHECKDB (N'EstacionamentoRotativo') WITH NO_INFOMSGS, ALL_ERRORMSGS, MAXDOP=1",
                    "DBCC CHECKCONSTRAINTS WITH ALL_CONSTRAINTS, ALL_ERRORMSGS"):
        cur=conn.execute(comando)
        n=0
        while True:
            if cur.description:
                n+=sum(1 for _ in cur)
            if not cur.nextset():
                break
        print(comando,"linhas retornadas",n)
        if n or cur.messages:
            raise RuntimeError("Consultar o diagnóstico no SQL Server antes de prosseguir.")


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dbcc', action='store_true', help='Checar integridade sem reparo')
    parser.add_argument('--medir', action='store_true', help='Medir 30 leituras por alternativa')
    parser.add_argument('--projeto', type=Path, default=ROOT, help='Raiz da versão SQL local auditada')
    opts=parser.parse_args()
    ROOT=opts.projeto.resolve()
    for rel in ('repositories/storage_repository.py','database/init.sql','services/veiculo_service.py',
                'dados/veiculos.json','dados/historico.json','dados/funcionarios.json',
                'dados/vagas.json','dados/acessos_externos.json'):
        if not (ROOT/rel).is_file():
            parser.error(f'Falta {rel}. Informe --projeto com a versão SQL completa. Consulte docs/README.md.')
    sys.path.insert(0,str(ROOT))
    import pyodbc
    from services.veiculo_service import validar_cpf, validar_placa, normalizar_placa
    from repositories import storage_repository as repo
    db=pyodbc.connect(r'DRIVER={ODBC Driver 18 for SQL Server};SERVER=.\SQLEXPRESS;DATABASE=EstacionamentoRotativo;Trusted_Connection=yes;Encrypt=yes;TrustServerCertificate=yes',timeout=10,autocommit=True)
    try:
        if opts.dbcc: checar(db)
        auditar(db)
        if opts.medir: medir(db)
    finally:
        db.close()
