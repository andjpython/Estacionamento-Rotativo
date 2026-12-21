# Estacionamento Rotativo | Fase 1 · v0.30

Esta entrega documenta o levantamento e a auditoria de uma cópia local com SQL Server. A aplicação da branch principal é anterior à cópia analisada. Esta revisão não substitui o backend nem executa migrações.

## Leitura

1. [Arquitetura da cópia analisada](arquitetura.md)
2. [29 casos de uso](casos-de-uso.md) e [conferência das regras](conferencia-regras.md)
3. [Hierarquia e permissões](hierarquia-permissoes.md)
4. [Questionário preliminar](roteiro-validacao-preliminar.md)
5. [Auditoria do SQL Server](auditoria-banco.md) e [resultados agregados](evidencias-banco.txt)

## Verificações locais

O [ensaio de cadastro fictício](../tests/cadastro_ficticio.sql) usa tabelas temporárias em uma sessão separada de SQL Server. Não exige o cadastro do condomínio.

O [utilitário de auditoria](../database/auditoria_local.py) depende da versão SQL local, dos seus repositórios Python e dos cinco arquivos legados. Informe apenas uma cópia confiável, pois o programa importa módulos dessa pasta. Use o interpretador do ambiente virtual dessa cópia, com pyodbc e o driver ODBC 18. A conexão usa autenticação integrada na instância local .\SQLEXPRESS, banco EstacionamentoRotativo.

    python -B -m database.auditoria_local --help
    python -B -m database.auditoria_local --projeto "CAMINHO_DA_VERSAO_SQL" --medir

A opção --dbcc executa verificações adicionais do motor. A versão anterior do aplicativo, isoladamente, não tem os pré-requisitos para repetir a auditoria. Não adicione arquivos operacionais ao repositório para executar os testes.
