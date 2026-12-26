# Etapa 1.5 | Banco de dados, integridade e escala

Versão 0.30 · 20/12/2026 · Base local EstacionamentoRotativo em .\SQLEXPRESS

**Parecer: não liberar a migração definitiva nem a operação com dados reais ainda.** Os testes do motor não indicaram corrupção. A aplicação admite divergências de horário, identidade, ocupação e persistência que exigem reconciliação antes de qualquer corte.

Escopo: consultas locais de leitura, comparação dos cinco arquivos em dados, revisão do código e ensaios sem gravar registros. A base oficial do condomínio ainda não foi identificada. Este diagnóstico não atesta a ocupação física do estacionamento. Nenhuma sessão de usuário, foto ou dado identificável integra este relatório.

## 1. Integridade estrutural

SQL Server 2025 Express 17.0.1000.7, ONLINE, compatibilidade 170, recuperação SIMPLE, verificação de páginas CHECKSUM. Arquivos de dados e log com 8 MiB cada. As tabelas e índices de usuário ocupavam 504 KiB em páginas usadas.

| Verificação realizada | Resultado local |
|---|---|
| DBCC CHECKDB sem reparo, MAXDOP 1 | Sem erros reportados |
| DBCC CHECKCONSTRAINTS com ALL_CONSTRAINTS e ALL_ERRORMSGS | Nenhuma violação reportada |
| Catálogo comparado aos nomes de tabelas de database/init.sql | 11 de 11 presentes, 79 colunas instaladas |
| Chaves e índices | 11 chaves primárias, 30 índices no total, nenhum desativado |
| Relacionamentos | 15 chaves estrangeiras habilitadas e confiáveis, sem órfãos detectados nos vínculos declarados |
| Validações CHECK | 15 habilitadas e confiáveis |
| Backup | Nenhum registro da base no histórico local consultado em msdb.dbo.backupset. Pode haver cópias externas ou histórico removido. Restauração não comprovada. |

A checagem dos nomes não comprova equivalência de todos os tipos, valores padrão ou versões de migração. As consultas ocorreram em momentos sucessivos, sem bloquear o sistema para criar uma fotografia transacional única.

## 2. Inventário e relacionamentos

| Tabela | Linhas | Papel e vínculos |
|---|---:|---|
| dbo.moradores | 5 | CPF único. Unidade gravada em bloco e apartamento. |
| dbo.veiculos | 6 | Placa única e morador obrigatório. Um morador está ligado a dois veículos. |
| dbo.tipos_vaga | 3 | Comum, pne e moto. |
| dbo.vagas | 45 | Todas ativas. Numeração e tipo coincidem com seed.sql. |
| dbo.ocupacoes | 2 | Vaga, veículo, situação e operadores. Ambas abertas. |
| dbo.tipos_acesso | 9 | Transporte, serviço e emergência. |
| dbo.acessos_externos | 0 | Tipo, categoria, situação e funcionários. Sem amostra operacional. |
| dbo.status_registro | 3 | Referência de situação para ocupações e acessos. |
| dbo.funcionarios | 3 | Três porteiros ativos. |
| rotativo.users | 0 | Nenhuma conta administrativa local, inclusive Master. |
| dbo.historico | 61 | Eventos com referência opcional ao funcionário e detalhes em JSON dentro do SQL. |

A contagem de chaves estrangeiras inclui três referências de operador em ocupações e duas referências a tipos de acesso, uma delas composta para validar a categoria. Revisar a utilidade do vínculo simples antes de qualquer remoção. O índice filtrado de rotativo.users permite um vínculo administrativo por funcionário não nulo. Os outros dois índices filtrados impedem ocupação aberta duplicada por vaga e veículo. Não cobrem unidade nem CPF.

## 3. Ocupações e consistência operacional

| Categoria | Ativas | Livres no banco | Ocupadas no banco |
|---|---:|---:|---:|
| Comuns | 15 | 13 | 2 |
| PcD | 15 | 15 | 0 |
| Motos | 15 | 15 | 0 |
| Total | 45 | 43 | 2 |

- As duas ocupações abertas apontam para 26/07/2025. Ambas excedem 72 horas, mesmo considerando o desvio de fuso. Não há funcionário de entrada identificado em nenhuma delas. Não atribuir infração, multa ou baixa automática a partir desse legado.
- Para as duas entradas coincidentes por placa e horário SQL com diferença inferior a dois segundos, o histórico indica 1 e 2 e o cadastro atual indica 16 e 17, respectivamente. Nenhuma saída ou remoção posterior foi encontrada para as placas abertas. Pode ter havido renumeração. Validar mapa e registros antes de decidir. O histórico original deve permanecer íntegro.
- Sem sobreposição detectada por veículo ou vaga, sem duplicidade ativa por CPF ou por bloco e apartamento, sem incompatibilidade de categoria, situação ou cronologia nas duas ocupações. Isso não prova que o sistema impeça novos conflitos. Os testes anteriores do CU19 aceitaram duas ocupações da mesma unidade.
- Nenhum CPF ou placa inválido pelos validadores locais. Sem duplicidade de matrícula, CPF ou placa normalizada. Nenhum morador sem unidade ou sem veículo ativo na amostra. Não houve verificação de identidade civil.
- Histórico com 25 entradas, 21 saídas de veículo, 2 remoções manuais, 10 logins e 3 logouts. Todas as 25 entradas estão sem matrícula e sem vínculo de funcionário. A diferença entre login e logout não comprova sessões em aberto. Nenhum grupo repetido em ação, placa, matrícula e horário. Sem detalhes JSON inválidos.
- Somente ocupações abertas foram encontradas, apesar das 21 saídas no histórico. A escrita atual recria apenas ocupações ativas. Não é possível concluir quais linhas encerradas existiram anteriormente.

## 4. Reconciliação dos arquivos

| Origem | Comparação com SQL |
|---|---|
| veiculos.json | 6 veículos. Uma placa com divergência de nome, bloco e apartamento. Um CPF está ligado a dados pessoais e unidades conflitantes no arquivo. |
| vagas.json | 45 posições coincidem em número, tipo, ocupação e placa. As duas entradas diferem no instante. |
| funcionarios.json | 3 coincidências em matrícula e nome. O arquivo não representa todos os atributos de perfil e estado. |
| historico.json | 61 de 61 ações e conteúdos de detalhes coincidem, contando repetições. As datas tipadas divergem em todos os registros. |
| acessos_externos.json | Nenhuma linha nas duas fontes. Não permite validar migração de acessos reais. |

Em repositories/storage_repository.py, _save_veiculos cria o morador com os dados do primeiro veículo encontrado para cada CPF. Uma segunda ficha diferente pode ser associada à primeira sem aviso. Solicitar conferência cadastral à administração por canal restrito. Não escolher o primeiro nome nem o arquivo mais recente como critério de verdade.

### Reprodução do desvio de horário

Comparando os campos de data nos detalhes com data_evento, os 61 instantes SQL aparecem aproximadamente 3 horas antes dos originais. A fração de segundo também é arredondada em datetimeoffset(0). As duas entradas das vagas apresentam o mesmo desvio.

Ensaio local com SELECT e parâmetro fictício 2026-01-01T14:00:00-03:00, sem INSERT. O objeto datetime passado pelo driver retornou 14:00Z. O texto ISO com deslocamento convertido para datetimeoffset retornou 17:00Z, o instante correto. O ensaio reproduz o efeito, sem comprovar cada etapa da importação antiga.

Proposta: padronizar a escrita com deslocamento explícito, validar leitura de volta e exibir no fuso do condomínio. Preservar o instante original e documentar correções por registro. Nunca somar três horas a todas as linhas indiscriminadamente. Testar 15 minutos, 72 horas e retorno após 10 minutos com relógio controlado.

## 5. Persistência e recuperação

1. A conexão padrão localhost retornou 08001 nesta sessão. A instância nomeada funcionou. SQLSERVER_HOST não estava definido. Validar o destino no início da aplicação e mostrar indisponibilidade quando falhar.
2. estacionamento.py, linhas 50 a 113, alterna leitura e escrita entre SQL e arquivos de forma independente. Se o arquivo falhar, a leitura pode retornar listas vazias e vagas padrão. Uma leitura antiga seguida por escrita SQL pode substituir dados atuais.
3. repositories/storage_repository.py, linhas 50 a 80, lê e salva em transações separadas. A gravação apaga seis tabelas e recria dados. Os identificadores podem mudar, moradores sem veículo podem desaparecer e veículos inativos deixam de ser carregados. A rotina de funcionários atribui ativo=1 ao atualizar registros recebidos. Não executar migração com uma lista antiga.
4. database/create_schema.py executa init.sql, que contém DROP TABLE. database/migrate_json_to_sql.py chama save_all. Nenhum deles foi executado. O script backup_operational_data.sql copia seis tabelas dentro do mesmo banco, sem abranger vagas, usuários e toda a estrutura. O ZIP de documentação também não é backup SQL.
5. Antes da intervenção, criar backup completo em destino protegido, restaurar em instância isolada, executar CHECKDB e conferir contagens. Confirmar retenção e metas de recuperação com a administração.

## 6. Desempenho e escala

Medição local com conexão já aberta, aquecimento e 30 repetições por alternativa. Sem navegador, rede externa ou concorrência. Os dois caminhos retornaram a mesma disponibilidade quando agregados.

| Leitura para calcular disponibilidade | Linhas transferidas | Mediana | Percentil 95 |
|---|---:|---:|---:|
| Cinco consultas dos carregadores do repositório | 115 | 3,94 ms | 4,92 ms |
| Uma consulta agregada por tipo sem ocupação aberta | 3 | 0,39 ms | 0,58 ms |

A diferença local foi de cerca de dez vezes. Não extrapolar para o servidor em produção. A consulta resumida serve ao painel de disponibilidade, não à ficha completa. O volume de histórico cresce sem necessidade nesse painel.

- Usar consultas específicas e paginação. Medir planos e leituras antes de criar índices. Avaliar veiculos(morador_id), historico(funcionario_id, data_evento), acesso ativo por placa e pesquisa da última saída por veículo. Os índices filtrados atuais ajudam na ocupação aberta, não na busca por saídas.
- Substituir a regravação integral por transações por operação. Na mesma transação, conferir elegibilidade e fila, garantir exclusividade, registrar operador e horário e gravar o evento. Repetições da mesma passagem devem ser idempotentes.
- Validar sob carga em cópia isolada com duas portarias, solicitações simultâneas e histórico crescente. Medir latência, falhas, bloqueios e duplicações. Não foi realizado teste de carga de escrita.

Na segunda execução, incluindo a contagem das vagas pelo Python, a mediana foi 14,943 ms no caminho completo e 0,715 ms no resumido. Os percentis 95 foram 39,092 ms e 5,263 ms. A variação reforça que o resultado útil é reduzir consultas e linhas lidas. Não há meta de latência validada.

## 7. Normalização e modelo recomendado

Proposta de evolução, sem criação de tabelas nesta etapa. O modelo atual já separa veículos, moradores, vagas e tipos. O principal problema de normalização é a repetição de identidade e unidade em fontes diferentes, somada à recriação de cadastros a partir de veículos.

| Entidade proposta | Relação e regra |
|---|---|
| Unidade | Identificador estável e unicidade por condomínio, bloco e apartamento. Preservar zeros e sufixos. |
| Pessoa e vínculo residencial | Identificador externo estável e CPF normalizado. Vínculo com unidade por intervalo de vigência. Permitir morador sem veículo. |
| Veículo e titularidade | Placa normalizada e vínculo com período de validade. Manter titular na data do evento mesmo após transferência. |
| Conta e perfil | Associar a pessoa ou funcionário à conta. Unificar autenticação, separar perfil de função no turno, registrar e-mail validado, suspensão, troca inicial e revogação de sessões. Resolver e-mails compartilhados antes de usar como identificador. |
| Passagem e acesso | Identificador único por passagem, canal manual ou câmera, instante, ordem, vínculo e prazo. Separar entrada temporária da ocupação. Impedir duplicação por nova leitura da placa. |
| Ocupação | Conservar entradas e saídas em linhas persistentes. Referenciar unidade, responsável, veículo e vaga. Usar instante de saída real no retorno de 10 minutos. |
| Autorização excepcional | Referenciar visita, responsável, supervisor, justificativa, validade e ocupação. Não criar um bloqueio absoluto por CPF ou unidade que impeça a exceção do CU22. |
| Auditoria e notificações | Registrar eventos sem apagar os anteriores. Associar correção ao evento original. Evitar alertas repetidos e separar mensagens de penalidades. |

Para CU19, serializar as decisões por unidade e responsável na mesma ordem em todas as transações. Proteger ocupações regulares simultâneas e exigir autorização válida separada para o segundo veículo de visita. A regra de uma vaga por veículo e uma por posição física continua obrigatória inclusive nas exceções.

**Lacunas do esquema atual.** CK_vagas_numero fixa a faixa de 1 a 45. A ampliação exige migração explícita. CK_acessos_categoria só contempla externo, serviço e emergência. Ainda faltam as modalidades e eventos temporários aprovados. O cadastro atual não possui e-mail em moradores, funcionários ou contas. A tabela de usuários aceita apenas Master e supervisor. A tabela de ocupações não preserva a unidade e o responsável na data da entrada. Antes de liberar acesso móvel, separar a visão de disponibilidade da ficha operacional.

## 8. Roteiro de migração e retirada do JSON

| Ordem | Trabalho | Evidência para avançar |
|---|---|---|
| 1 | Validar instância e identidade da base, fazer backup e restaurar em ambiente independente | Restauração verificada e testes de integridade aprovados |
| 2 | Congelar cópias dos cinco arquivos e obter esquema sem dados pessoais do condomínio | Inventário, mapeamento de campos e origem responsável por cada dado |
| 3 | Importar em área isolada, preservando valores originais e registrando conflitos | Resolver o CPF conflitante, o mapa de vagas e a origem dos horários. Não inventar operador ausente |
| 4 | Aplicar migrações incrementais versionadas e implementar transações pontuais | Repetir a importação sem duplicar registros. Conservar IDs, moradores sem veículo e ocupações fechadas |
| 5 | Testar falha de conexão, concorrência e permissões em cópia | Sem escrita em arquivo, sem sucesso falso, sem perda de eventos ou duplicação ativa. Verificar conta administrativa antes do corte |
| 6 | Desativar leitura, gravação, inicialização e fallback de arquivos no servidor | Operação completa sem pasta dados. Banco indisponível deve resultar em falha explícita. Manter arquivos legados protegidos fora do fluxo operacional |
| 7 | Validar corte e reversão | Conciliar saldos, últimos eventos e novos registros. Reversão controlada por versão e backup, nunca por alternância silenciosa para JSON |

A retirada é dos arquivos de persistência. O formato das respostas HTTP e os detalhes estruturados de eventos no SQL são decisões independentes. Campos críticos de auditoria devem ter colunas próprias.

## 9. Integração com o condomínio e decisões para validação

O banco oficial, a interface e a frequência de atualização seguem desconhecidos. Manter uma camada de integração separada, sem escrita na origem até definir responsabilidades. Solicitar somente dicionário de dados e exemplos sintéticos. Definir identificador externo, atualização incremental, desligamentos, fonte das permissões PcD e procedimento de correção. Os dez cadastros simulados de tests/cadastro_ficticio.sql são independentes dos cinco moradores observados na base local.

1. O banco local representa treinamento, importação antiga ou operação? Quem confirma as duas entradas abertas e o mapa de vagas em vigor na época?
2. Como resolver o conflito de CPF e registrar transferências de unidade sem reescrever o histórico?
3. Quais prazos de retenção, perda máxima de dados e tempo máximo de recuperação são aceitáveis? Quem mantém as cópias externas?
4. Qual interface oficial pode ser consultada e como as alterações serão comunicadas?
5. Quem responde pela primeira conta Master e pela validação de acesso após a migração?

## 10. Como repetir

Na raiz do projeto, com o ambiente virtual existente e permissão local de leitura e verificação, executar:

    .\.venv\Scripts\python.exe -B -X utf8 -m database.auditoria_local --dbcc --medir

O utilitário usa a instância local fixa .\SQLEXPRESS e depende dos carregadores atuais, das tabelas e dos cinco arquivos legados. Rodar antes de retirar os arquivos. Sem as opções, executa apenas as consultas e comparações básicas. As opções ativam os testes do motor e as medições. Os resultados de referência estão em evidencias-banco.txt. A inspeção de código, o histórico de backups e os levantamentos complementares do catálogo foram feitos separadamente.

**Limites da etapa.** Não foram realizados reparos, alterações no banco, migração, restauração, simulação de carga de escrita, envio de e-mail ou publicação. A condição da instalação do condomínio continua desconhecida. As decisões de regulamentação ainda abertas permanecem no roteiro de validação.
