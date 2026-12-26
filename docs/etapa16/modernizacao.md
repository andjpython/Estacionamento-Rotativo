# Etapa 1.6 | Modernização tecnológica · v0.31

26/12/2026 · Cópia SQL local do Estacionamento Rotativo · Windows x64

**Recomendação para a fase de implementação.** Adotar Python 3.15.3 e manter Flask 3.1.3 em homologação. Migrar o conjunto de dependências em ambiente novo. Antes de operar com dados reais, corrigir o tratamento dos horários e a gravação integral das tabelas. O projeto em uso permanece inalterado.

## Versões e decisões

| Componente | Local | Candidato | Evidência |
|---|---|---|---|
| Python | 3.14.7 | 3.15.3 | Também testado no 3.15.2 já instalado. O 3.14.11 permanece alternativa na série anterior, sem teste nesta rodada. |
| Flask | 3.1.3 | 3.1.3 | Mesma versão no PyPI e nos testes |
| Jinja2 e Werkzeug | 3.1.6 e 3.1.9 | Manter | Renderização e cliente HTTP em memória |
| pyodbc | 5.3.0 | 5.5.0 | A instalação somente com binários do 5.3.0 falhou em CPython 3.15 para Windows x64. O 5.5.0 conectou. |
| bcrypt | 5.0.0 | 5.1.0 | Geração e validação de uma senha sintética |
| pytz | 2026.5 | 2026.6 | Teste de horário de São Paulo |
| Click | 8.5.0 | 8.5.1 | Dependência indireta resolvida pelo pip |
| ODBC Driver 18 | 18.7.1.1 | Manter | Versão da DLL compatível com a referência para Windows |
| SQL Server Express 2025 | 17.0.1000.7 | Avaliar CU11 + GDR 17.0.5075.4 | A Microsoft também lista GDR 17.0.1165.4 na linha sem CU. Escolher a linha de manutenção e verificar novamente antes da intervenção. Nenhuma atualização do motor executada. |
| Servidor web | app.run | Waitress 3.0.2 em homologação | Inicialização e encerramento em porta local temporária. Sem exposição externa. |

O Flask atende o backend e usa Jinja para gerar HTML. O navegador executa CSS e JavaScript. Manter a interface atual como base para a versão responsiva. O Node 24.18.0 serviu para verificação sintática. A próxima arquitetura deve definir atualização de vagas, indicador de desconexão, controle de sessão e HTTPS antes de qualquer exposição do portal.

## Ensaios

Os dois ambientes virtuais passaram no pip check. O ensaio adicional usou a distribuição portátil oficial do Python 3.15.3 para Windows x64, SHA-256 conferido com Python.org, com os pacotes do ambiente isolado 3.15.2. Não substituiu o interpretador do sistema.

Nas três execuções, foram registradas 34 rotas, renderizados 4 templates, verificados 5 scripts e geradas 45 vagas em memória. O cliente Flask retornou 200 em /, /sistema, /static/style.css e /static/script.js. Essas verificações não cobrem todas as rotas. A integração com SQL utilizou somente SELECT. Não houve teste de escrita, carga, autenticação real, notificações, navegador móvel ou câmera.

**Achado reproduzido em todas as versões.** O instante fictício 14h00 de São Paulo em 01/01/2026 equivale a 17h00 UTC. O parâmetro datetime direto retornou 14h00 UTC. O texto ISO com deslocamento explícito convertido em datetimeoffset retornou 17h00 UTC. O False nos registros indica esse desvio. Atualizar o driver Python isoladamente não resolve. Exigir conversão explícita e ensaio de ida e volta em cópia restaurada antes de validar alertas. Não ajustar todo o legado em bloco.

## Ordem de implantação proposta

1. Preparar uma cópia restaurável do banco e testes de regressão para os prazos, perfis, fila de entrada e ocupação simultânea.
2. Criar ambiente virtual novo com o instalador regular do Python 3.15.3 e repetir os ensaios. Separar instalação e inicialização, pois iniciar.bat hoje reinstala as dependências antigas.
3. Corrigir horários, substituir save_all por operações transacionais pontuais e retirar o fallback de arquivos após conciliação. Usar uma instância explícita e confirmar o destino antes de conectar.
4. Atualizar o SQL Express em uma janela separada, com restauração ensaiada e reteste do driver. Não aplicar correções ao motor com base apenas neste relatório.
5. Avaliar Waitress atrás de uma camada HTTPS em homologação e medir concorrência. Validar o painel móvel com usuários fictícios e permissões restritas. Manter a visão computacional em ambiente próprio na fase prevista.

## Reprodução

O arquivo requirements-teste.txt contém as versões exatas do ambiente candidato. Usar um ambiente descartável do Python 3.15 para Windows x64. Ajustar o caminho da cópia local confiável. O programa importa código dessa pasta, exige Node no PATH e acesso integrado ao SQL Express local. A branch de documentação no GitHub não contém todos os módulos da cópia SQL.

    python -m pip install --only-binary=:all: -r requirements-teste.txt
    python -m pip check
    python -B verificar.py "CAMINHO_DA_COPIA_SQL" --waitress

Evidências em atual.txt, candidato.txt e python3153.txt. A pasta não contém registros operacionais.

## Referências

[Python para Windows](https://www.python.org/downloads/windows/) · [Python 3.15.3 e SHA-256](https://www.python.org/downloads/release/python-3153/) · [Flask](https://pypi.org/project/Flask/) · [Jinja2](https://pypi.org/project/Jinja2/) · [Werkzeug](https://pypi.org/project/Werkzeug/) · [pyodbc](https://pypi.org/project/pyodbc/) · [bcrypt](https://pypi.org/project/bcrypt/) · [pytz](https://pypi.org/project/pytz/2026.6/) · [Waitress no Windows](https://flask.palletsprojects.com/en/stable/deploying/waitress/) · [SQL Server 2025](https://learn.microsoft.com/en-us/troubleshoot/sql/releases/sqlserver-2025/build-versions) · [ODBC](https://learn.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server)
