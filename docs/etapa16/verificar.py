"""Executar com -B e a raiz da cópia SQL como primeiro argumento."""
import sys, re, subprocess, secrets, os
from datetime import datetime, timezone
from pathlib import Path
from importlib.metadata import version
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root))
os.environ['FLASK_SECRET_KEY']=secrets.token_hex(32)
import bcrypt, pyodbc, pytz
from app import app
from services.vaga_service import gerar_vagas_padrao
print('Python',sys.version.split()[0])
for p in ('Flask','Jinja2','Werkzeug','pyodbc','pytz','bcrypt','click'):
    print(p,version(p))
app.testing=True
client=app.test_client()
for route in ['/','/sistema','/static/style.css','/static/script.js']:
    with client.get(route) as response:
        assert response.status_code==200 and response.data
        print(route,200)
print('Rotas sem static',len([r for r in app.url_map.iter_rules() if r.endpoint!='static']))
scripts=0
with app.test_request_context('/'):
    for name in app.jinja_env.list_templates():
        html=app.jinja_env.get_template(name).render(nome_supervisor='Teste',role='SUPERVISOR')
        for block in re.findall(r'<script[^>]*>(.*?)</script>',html,re.S|re.I):
            if block.strip():
                subprocess.run(['node','--check'],input=block.encode('utf-8'),check=True)
                scripts+=1
for file in (root/'static').glob('*.js'):
    subprocess.run(['node','--check',str(file)],check=True)
    scripts+=1
print('Templates',len(app.jinja_env.list_templates()),'scripts',scripts)
assert len(gerar_vagas_padrao())==45
key=secrets.token_bytes(20)
assert bcrypt.checkpw(key,bcrypt.hashpw(key,bcrypt.gensalt()))
print('Vagas e bcrypt OK')
if '--waitress' in sys.argv:
    from waitress import create_server
    server=create_server(app,host='127.0.0.1',port=0,threads=1)
    server.task_dispatcher.shutdown()
    server.close()
    print('Waitress',version('waitress'),'inicializacao local OK')
dt=pytz.timezone('America/Sao_Paulo').localize(datetime(2026,1,1,14))
db=pyodbc.connect(r'DRIVER={ODBC Driver 18 for SQL Server};SERVER=.\SQLEXPRESS;DATABASE=EstacionamentoRotativo;Trusted_Connection=yes;Encrypt=yes;TrustServerCertificate=yes',timeout=8)
try:
    print('SQL',db.execute("SELECT CONVERT(varchar(50),SERVERPROPERTY('ProductVersion'))").fetchone()[0],db.getinfo(pyodbc.SQL_DRIVER_VER))
    for param in (dt,dt.isoformat()):
        result=db.execute("SELECT CONVERT(varchar(40),CAST(? AS datetimeoffset(0)),127)",param).fetchone()[0]
        print(type(param).__name__,result,datetime.fromisoformat(result)==dt.astimezone(timezone.utc))
finally:
    db.close()
