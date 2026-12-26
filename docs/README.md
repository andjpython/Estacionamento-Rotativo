# Estacionamento Rotativo | Fase 1 · v0.33

Esta entrega documenta o levantamento e a auditoria de uma cópia local com SQL Server. A aplicação da branch principal é anterior à cópia analisada. Esta revisão não substitui o backend nem executa migrações.

## Leitura

Comece pelo [plano das 38 etapas](plano-mestre.md). A etapa 1.3 segue parcial. Esta publicação mantém a aplicação atual intacta.

1. [Arquitetura da cópia analisada](arquitetura.md)
2. [29 casos de uso](casos-de-uso.md) e [conferência das regras](conferencia-regras.md)
3. [Hierarquia e permissões](hierarquia-permissoes.md)
4. [Questionário preliminar](roteiro-validacao-preliminar.md)
5. [Auditoria do SQL Server](auditoria-banco.md) e [resultados agregados](evidencias-banco.txt)

6. [Versões e compatibilidade](etapa16/modernizacao.md) · [ambiente atual](etapa16/atual.txt) · [Python 3.15.2](etapa16/candidato.txt) · [Python 3.15.3](etapa16/python3153.txt)
7. [Oito diagramas e fontes editáveis](etapa17/README.md) · [painel offline](etapa17/index.html)

Para usar o painel, salve o arquivo index.html da pasta etapa17 e abra-o no navegador. O arquivo inclui os diagramas e a busca pelos 29 casos. No GitHub, use os links SVG no índice dos diagramas para visualizá-los sem executar HTML.

## Verificações locais

O [ensaio de cadastro fictício](../tests/cadastro_ficticio.sql) usa tabelas temporárias em uma sessão separada de SQL Server. Não exige o cadastro do condomínio.

O [utilitário de auditoria](../database/auditoria_local.py) depende da versão SQL local, dos seus repositórios Python e dos cinco arquivos legados. Informe apenas uma cópia confiável, pois o programa importa módulos dessa pasta. Use o interpretador do ambiente virtual dessa cópia, com pyodbc e o driver ODBC 18. A conexão usa autenticação integrada na instância local .\SQLEXPRESS, banco EstacionamentoRotativo.

    python -B -m database.auditoria_local --help
    python -B -m database.auditoria_local --projeto "CAMINHO_DA_VERSAO_SQL" --medir

A opção --dbcc executa verificações adicionais do motor. A versão anterior do aplicativo, isoladamente, não tem os pré-requisitos para repetir a auditoria. Não adicione arquivos operacionais ao repositório para executar os testes.
