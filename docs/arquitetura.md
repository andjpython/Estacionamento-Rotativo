# Estacionamento Rotativo — Etapa 1 | Arquitetura

Análise estática de uma cópia local de Estacionamento-Rotativo. Caminhos abaixo relativos a essa pasta. A aplicação não foi iniciada e o banco não foi consultado. A pasta examinada não foi reconhecida pelo Git como repositório.

## Mapa do sistema

- iniciar.bat prepara a .venv, instala dependências, remove flask-cors e executa app.py. O ambiente pode mudar a cada inicialização. A .venv consultada usa Python 3.14.7 e Flask 3.1.3. requirements.txt fixa Flask nessa versão.
- app.py cria uma aplicação Flask, configura sessões, registra cinco Blueprints e declara cinco rotas próprias. Há 34 declarações de rota no total, contando métodos distintos no mesmo caminho separadamente.
- templates/ contém quatro páginas renderizadas pelo Flask com Jinja. O navegador executa JavaScript em static/script.js e nos próprios templates. Há chamadas fetch para a API da mesma aplicação. Exemplo em templates/sistema.html, linha 526.
- routes/ agrupa autenticação, supervisão, funcionários, veículos e acessos externos. services/ reúne regras de vagas, veículos, histórico, funcionários, autenticação e acessos. Parte da coordenação continua nas rotas e em estacionamento.py.
- A autenticação administrativa usa services/auth_service.py e repositories/user_repository.py. As operações de estacionamento passam por estacionamento.py e repositories/storage_repository.py. database/connection.py gerencia conexões e transações com pyodbc.
- database/init.sql descreve 11 tabelas, incluindo rotativo.users e dbo.funcionarios. Há scripts adicionais de alteração e migração. O esquema instalado precisa ser comparado com esses arquivos.

## Prioridades e evidências

1. **Evitar sobrescrita concorrente.** Em routes/veiculos_routes.py, linhas 107–120, estacionar envolve leitura, decisão e gravação. Em repositories/storage_repository.py, linhas 50–80, a leitura e a escrita usam transações separadas. A escrita exclui todo o conteúdo de histórico, acessos externos, ocupações, veículos, moradores e vagas, depois reconstrói os registros, incluindo apenas ocupações ativas na rotina de ocupações. O login também chama salvar_dados (routes/funcionarios_routes.py, linhas 34–42). O rollback protege a gravação em caso de erro. Duas leituras anteriores à primeira gravação ainda podem produzir uma segunda gravação desatualizada. Verificar também a preservação de ocupações encerradas e identificadores.
2. **Manter uma fonte de dados confiável.** estacionamento.py, linhas 72–113, trata falhas de leitura e escrita SQL separadamente com JSON. Uma leitura local seguida de gravação SQL bem-sucedida pode levar dados antigos ao banco. Uma escrita local pode deixar de aparecer quando o SQL voltar. Comparar as fontes sem mesclá-las automaticamente. Em produção, interromper operações afetadas quando o SQL estiver indisponível e reservar JSON para migração explícita.
3. **Preparar múltiplos processos.** routes/funcionarios_routes.py, linha 18, mantém matrículas conectadas em um conjunto local. routes/veiculos_routes.py, linha 33, usa esse conjunto na autorização. Outro processo pode rejeitar o mesmo funcionário. Separar presença de autorização e usar estado compartilhado quando necessário.
4. **Revisar privacidade.** Em app.py, /vagas-completas inclui proprietário, bloco e apartamento sem exigir sessão na própria rota. Confirmar quais perfis precisam desses campos. A exposição externa depende da implantação.
5. **Reduzir custo das consultas.** /vagas carrega inclusive o histórico (routes/veiculos_routes.py, linha 199). /vagas-completas procura cada placa percorrendo veículos. Criar consultas específicas, paginar histórico e medir latência com volumes representativos.

## Plano de refatoração

Manter o monólito modular. Migrar um fluxo por vez, preservando os contratos HTTP utilizados pelas telas. A rota valida a requisição e a sessão, o serviço executa a regra e os repositórios alteram somente os registros envolvidos dentro da mesma transação.

- Etapa 2 — Confrontar documentação, roteiro DOCX, telas e serviços. Registrar regra esperada, comportamento encontrado e teste reproduzível. Cobrir perfis, vagas especiais, tempo excedido, saída, acessos externos e concorrência. Usar base isolada. Não foram localizados testes Python pelo padrão test*.py.
- Etapa 3 — Conferir versões estáveis e compatibilidade de Python, Flask, Jinja, pyodbc, driver ODBC, bcrypt e demais dependências. Validar em ambiente separado com os testes da etapa anterior.
- Etapa 4 — Começar pela auditoria de integridade em leitura, comparar chaves, índices, duplicidades, vínculos órfãos, ocupações simultâneas e divergências SQL/JSON. Validar restauração de backup em cópia isolada antes de migrar dados. Implementar gravações pontuais, testar concorrência e falhas, medir desempenho e só então ampliar processos e avaliar atualizações em tempo real.
