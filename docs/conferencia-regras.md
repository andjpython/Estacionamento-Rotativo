# Fase 1 | Conferência inicial das regras

Ensaios iniciais com dados fictícios em memória. Conferência posterior do inventário por SELECT no SQL Express. As regras observadas ainda precisam de validação pelo condomínio.

| Evidência | Resultado |
|---|---|
| services/vaga_service.py, gerar_vagas_padrao | Gerou 15 vagas PNE, 15 comuns e 15 para motos, conforme DOCUMENTACAO_SISTEMA.md. Base SQL confirmada abaixo. Sem vistoria física. |
| estacionar_veiculo_morador | Duas placas da mesma unidade ocuparam duas vagas comuns. Repetir a primeira manteve duas ocupações. A regra confirmada no CU19 impede a segunda ocupação. Correção pendente. |
| verificar_tempo_excedido_moradores | 71 h sem alerta, 73 h com alerta. O serviço retorna 73 h totais. Pela expressão em routes/veiculos_routes.py, linha 221, tempo_excedido será 4.380 minutos em vez de 60 se o campo representar apenas excesso. Conferir consumidores antes de alterar. |
| services/acesso_service.py, calcular_status_acesso | Com limite de 15 min, aos 900 e 901 segundos o resultado foi regular e aos 904 irregular. O cálculo arredonda antes da comparação. Proposta de comparar tempo exato e arredondar apenas na exibição. |
| Teste_estacionamento_rotativo.docx e services/veiculo_service.py | O roteiro repete CPF com nomes e unidades distintos. Não informa se é um teste negativo. Tratar como conflito de identidade no ensaio, sem importar dados. |
| estacionamento.py, linhas 139 a 159 | A remoção por CPF escolhe o primeiro veículo e libera sua vaga se ocupada. Validar seleção por placa e saída registrada antes de desativar. |

Distinguir quantidade cadastrada de quantidade estacionada. Permanecem em revisão prazos, exceções e acesso por cargo. A regra de somente leitura do morador está confirmada.

## Inventário e modalidades de acesso

Consulta de leitura em .\SQLEXPRESS, banco EstacionamentoRotativo, tabelas dbo.vagas e dbo.tipos_vaga. A conexão padrão localhost falhou nesta verificação. A instância nomeada foi informada apenas para a consulta.

| Categoria | Código | Numeração | Vagas ativas |
|---|---|---|---:|
| PcD | pne | 1 a 15 | 15 |
| Normal | comum | 16 a 30 | 15 |
| Moto | moto | 31 a 45 | 15 |

Total de 45 vagas ativas de moradores, incluindo as reservadas. Não equivale à disponibilidade instantânea. Conferido com README.md, DOCUMENTACAO_SISTEMA.md, config.py e database/seed.sql.

A tabela dbo.tipos_acesso separa transporte rápido (Uber, táxi, moto Uber, 15 min), serviço/caminhão (prazo do porteiro) e emergência (emergência, ambulância, polícia e bombeiros, sem limite). Acessos externos não descontam vagas de moradores.

O README registra remoção das vagas de visitantes. Isso não determina se visitantes podem entrar. Entrega, mudança e visita foram indicadas como modalidades distintas pelo responsável pelo projeto. Não há tipos específicos no SQL, config.py ou seletor em templates/sistema.html. Não presumir equivalência com serviço/caminhão. Validar locais de parada, capacidade, autorização e prazos separadamente. Não somar vagas adicionais sem evidência.

## Regras confirmadas para CU15 e CU17

Táxi e Uber têm cadastro no momento da entrada e 15 minutos de tolerância. Testar 15 min exatos e 15 min e 1 s. O arredondamento observado acima precisa de correção. Moto Uber mantém a configuração existente de 15 min.

Serviços públicos, ambulância, polícia e Forças Armadas não têm limite de permanência. Preservar a entrada e a saída sem alertas de prazo. A categoria de emergência existente inclui bombeiros. Faltam tipos explícitos para serviços públicos e Forças Armadas no inventário SQL e em config.py. Separar esses tipos dos prestadores sujeitos a prazo. Validar tela, API e persistência na implementação, inclusive após recarregar os dados.
CU20 e CU21. Entregas e mudanças têm tolerância confirmada de 15 minutos a partir da entrada. A localização e a capacidade de parada continuam em aberto.
CU22. A visita é exceção sujeita a vaga disponível, vinculada pelo CPF do anfitrião e orientada pelo porteiro conforme indicação do sistema. Não cria vagas adicionais. Rever a regra de exclusividade de moradores. O prazo é de 72 horas, igual ao dos moradores. Se o anfitrião já ocupa vaga, a visita tem 15 minutos de acesso sem estacionar. Aguardar a saída do veículo do anfitrião para o estacionamento regular, sujeito ao CU19 e à disponibilidade. O supervisor pode prorrogar o acesso temporário ou autorizar uma segunda vaga disponível para a visita. Ambas as decisões exigem justificativa. A duração da prorrogação é definida pelo supervisor mediante justificativa. Para a segunda vaga excepcional, o supervisor define o prazo mediante justificativa obrigatória. Confirmar quantidade de prorrogações e categorias.
CU23 a CU27. Morador sem vaga pode entrar por 15 minutos. Separar do estacionamento de 72 horas. Registrar histórico individual e aviso de excesso no portal. Multa possível após análise. Encaminhamento de imagens em fase futura, condicionado à validação do destinatário e da finalidade.
CU28 confirmado. Durante os 15 minutos, se surgir vaga compatível, o morador pode solicitar ao porteiro a conversão em estacionamento de até 72 horas sem sair e retornar. Proposta de contar as 72 horas da confirmação da ocupação.
CU29. Prioridade pela passagem no portão, independente do canal de identificação. A tela de consulta não gera reserva. O sistema indica a vaga ao porteiro e ao morador e mantém contagens atualizadas. Sem vaga, aplicar CU23 se o morador optar por entrar. Validar em teste a ordem quando a identificação manual terminar após a leitura automática de uma passagem posterior.
CU19 e CU23. Um veículo estacionado por unidade e um por CPF. Atingido qualquer limite, o segundo veículo do morador pode entrar por 15 minutos, mesmo com vagas livres. Os índices de ocupação ativa por veículo e vaga não garantem sozinhos esses limites.
CU13. Opção B proposta para lotação das vagas comuns, pendente de validação. Conferir destinação e sinalização das 15 vagas PcD. Autorização do supervisor não substitui credencial exigida pelo CTB, art. 181, XX.
CU13. Confirmada a atribuição automática de vaga comum disponível ao carro do morador elegível quando todas as vagas PcD estiverem ocupadas, sem autorização adicional. Respeitar CU19 e CU29.
CU14. Após completar 72 horas, aguardar 10 minutos desde a saída registrada para voltar a estacionar. Aos 10 minutos exatos, reavaliar disponibilidade, limites e ordem de chegada.

## Etapa 1.3 | Ensaios iniciais da versão 0.19

Testes isolados de services/vaga_service.py com dados fictícios em memória, sem servidor HTTP ou banco. Cada retorno foi testado separadamente com relógio simulado e saída após 4.320 minutos. As regras do catálogo permanecem inalteradas.

| Caso | Esperado | Observado |
|---|---|---|
| CU14, retorno imediato | Bloquear estacionamento | Aceito |
| CU14, retorno após 9 min 59 s | Bloquear estacionamento | Aceito |
| CU14, retorno após 10 min | Permitir se elegível | Aceito, mas sem verificar intervalo |
| CU19, mesmo CPF e unidade, carro e moto | Somente uma ocupação | Duas ocupações, vagas 16 e 31 |
| CU13, 15 vagas PcD ocupadas e comuns livres | Atribuir comum automaticamente a carro elegível | Pedido PcD recusado. Pedido manual de comum atribuiu a vaga 16 |

A rotina de entrada recebe a categoria escolhida na tela e procura a primeira vaga livre dessa categoria. O caminho examinado em routes/veiculos_routes.py não aplica espera após a saída. Priorizar testes de regressão para os três casos antes de alterar o fluxo. A aplicação da espera a saídas antecipadas continua em aberto no roteiro CU14.
Versão 0.20. CU14 ganhou uma proposta de avisos ainda não aprovada. A análise de hierarquia e os testes pendentes da etapa 1.4 estão em hierarquia-permissoes.md. A espera de 10 minutos em saídas antecipadas continua em aberto.
Versão 0.21. CU04. Matriz de gestão de funcionários aprovada para desenvolvimento. O supervisor não pode cadastrar outro supervisor. Distinguir suspensão temporária de desligamento definitivo e preservar a auditoria. Implementação e testes pendentes.
Versão 0.22. CU03. Matrícula e senha individual para porteiro, supervisor e Master, sem 2FA obrigatório. A portaria ainda usa apenas matrícula. Implementação e testes pendentes.
Versão 0.23. CU03. Aprovadas a geração automática de senha provisória e a troca obrigatória no primeiro acesso de porteiros, supervisores e Master. Canal de entrega, implementação e testes pendentes.
Versão 0.24. CU03. E-mail obrigatório no cadastro da equipe e recuperação automática por e-mail. A consulta de metadados do SQL Express não encontrou a coluna de e-mail em dbo.funcionarios ou rotativo.users. Os campos de e-mail encontrados em templates/index.html não integram o cadastro da equipe. Migração, implementação e testes pendentes.
Versão 0.25. CU01 e CU25. Morador com e-mail obrigatório e login por CPF ou e-mail, sempre com senha. A consulta de metadados do SQL Express confirmou que dbo.moradores não possui coluna de e-mail. Migração e implementação pendentes.

## Versão 0.26 | CU01 e CU25 | Simulação de origem cadastral

O banco do condomínio é a origem prevista. Ainda não conhecemos o esquema ou a interface disponível. Não há integração ativa. A gestão de credenciais do aplicativo permanece separada do cadastro oficial.

Para repetir, abrir uma nova sessão no SQL Server local em tempdb, executar tests/cadastro_ficticio.sql inteiro e fechar a conexão. As tabelas temporárias desaparecem ao desconectar. O script no backup permite recriar os dados.

Duas execuções independentes no SQL Express local retornaram o mesmo resultado para 10 pessoas fictícias e 4 veículos. Quatro registros passaram pelas verificações simuladas, um estava inativo, um sem e-mail, dois com CPF repetido e dois com e-mail compartilhado. Há moradores da mesma unidade, apartamento de mesmo número em blocos diferentes, pessoa sem veículo e pessoa com dois veículos. O e-mail compartilhado é uma pendência para revisão, sem rejeição automática definida.

CPFs deliberadamente inválidos e códigos de veículos fictícios. O ensaio não valida dígitos de CPF, placas, login, envio de e-mail nem o fluxo web. Para mapear a origem solicitar apenas o esquema sem dados pessoais e confirmar como as atualizações chegam à aplicação.
Versão 0.27. CU03. Encerramento manual pelo porteiro. routes/funcionarios_routes.py, linhas 50 a 65, já confere a matrícula da sessão e solicita o registro da saída. Fluxo não testado em execução. CU01. Identificação do banco oficial pendente de consulta à administração.
Versão 0.28. Questão 6A confirmada. Recuperação por perda de acesso ao e-mail ou celular exclusiva do Master. Senha esquecida com acesso ao endereço cadastrado mantém a recuperação automática. Respostas 1B, 2B, 3B, 4C e 5A aguardam confirmação do item a que se refere a letra C adicional.
Versão 0.29. Sequência aprovada na etapa 1.4: 1B, 2B, 3B, 4C, 5A e 6B. A decisão 6B substitui a 6A da versão 0.28. Recuperação presencial com identificação e validação administrativa em caso de perda do e-mail ou celular. Senha esquecida com acesso ao e-mail mantém o fluxo automático. Implementação e testes pendentes.
Versão 0.30. Etapa 1.5. Ver [auditoria local](auditoria-banco.md) e [saída agregada](evidencias-banco.txt). As divergências de fuso, atribuição de vagas e identidade precisam de reconciliação antes de migrar.
