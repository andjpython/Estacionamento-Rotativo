# Estacionamento Rotativo | Casos de uso da modernização

Versão 0.30 para revisão. Requisitos futuros, sem alteração operacional.

## Decisões confirmadas

SQL Server será a única fonte de persistência operacional da aplicação. A fonte prevista para os dados cadastrais é o banco do condomínio. Tecnologia, campos, integração e responsabilidades por correções aguardam confirmação. Não presumir acesso de escrita à origem. Eliminar arquivos JSON da execução, inclusive em falhas. O formato de resposta HTTP pode continuar em JSON. O perfil Morador é exclusivamente de leitura. Pode consultar a disponibilidade de vagas e o próprio histórico. Não pode reservar, ocupar ou liberar vagas, registrar entradas ou saídas, alterar cadastros ou executar qualquer outra operação de escrita sobre dados do estacionamento. A equipe consulta movimentações conforme o cargo. A câmera entra após as correções e atualizações, com piloto em celular via Bluetooth e YOLO.

## CU14 | Avisos de permanência propostos para validação

Para ocupações de 72 horas, consultar o condomínio sobre avisos no aplicativo do morador. Os horários abaixo ainda não foram aprovados.

| Tempo restante | Mensagem ou ação proposta |
|---|---|
| 24 horas | Informar a data e a hora previstas para a saída |
| 12 horas | Lembrar o prazo |
| 6 horas | Avisar que faltam seis horas |
| 1 hora | Destacar o horário de saída |
| 15 minutos | Enviar o último aviso preventivo |
| Após 72 horas | Registrar ocorrência para análise, sem multa automática |

Testes propostos: emitir no máximo um aviso por marco e ocupação, inclusive após reinício. Cancelar avisos futuros na saída. Não aplicar esta sequência aos acessos de 15 minutos ou prazos excepcionais. Às 72 horas exatas não há excesso. Confirmar destinatário para visitas e procedimento sem conexão.

## Hierarquia proposta para validação

Consultar a [matriz de permissões e os testes da etapa 1.4](hierarquia-permissoes.md).

| Perfil | Ações propostas | Limites |
|---|---|---|
| Morador | Consultar vagas disponíveis e histórico próprio | Somente leitura, sem dados de terceiros ou funções da portaria |
| Nível 1 · Porteiro | Conferir veículo e vínculo, registrar entradas, saídas e consultar ocupações do turno | Sem gestão de contas ou alteração de histórico |
| Nível 2 · Supervisor | Supervisionar turnos, autorizar exceções de visita (CU22), revisar ocorrências, cadastrar, editar e suspender temporariamente porteiros | Sem conceder o próprio nível ou superior |
| Nível 3 · Master | Administrar credenciais, perfis e auditoria | Sem apagar trilhas ou consultar dados pessoais sem finalidade operacional |

O morador tem perfil separado da hierarquia funcional. Validar permissões no servidor a cada operação. Definir com a administração quem aprova cadastros e quais campos cada cargo pode consultar.

## Cenários e critérios de aceite

| ID | Ator e ação | Resultado verificável |
|---|---|---|
| CU01 | Sistema consulta o cadastro de moradores do condomínio, inclusive sem veículo | Validar nome, CPF, e-mail obrigatório, bloco e apartamento. Impedir CPF duplicado e preservar moradores diferentes na mesma unidade. |
| CU02 | Supervisor vincula, transfere ou desativa veículo | Normalizar placa, impedir vínculo ativo conflitante e manter histórico do titular anterior. |
| CU03 | Porteiro, supervisor e Master entram com matrícula e senha individual | Recusar matrícula isolada ou senha incorreta. Sem 2FA obrigatório. Exigir e-mail no cadastro da equipe e permitir recuperação automática de senha esquecida pelo endereço cadastrado. Em caso de perda de acesso ao e-mail ou celular, exigir recuperação presencial com identificação e validação administrativa. Gerar a senha provisória automaticamente no cadastro, enviá-la ao e-mail cadastrado e exigir sua troca no primeiro acesso antes de liberar as funções do cargo. Registrar operador e turno. O porteiro encerra o próprio turno manualmente. Master ou supervisor pode encerrar sessão esquecida mediante justificativa. O supervisor pode substituir o porteiro com credencial própria e auditoria. Após suspensão, negar a próxima operação inclusive em sessão aberta. |
| CU04 | Gestor administra funcionários | Master e supervisor cadastram, editam e suspendem temporariamente e reativam porteiros. O Master gerencia suspensões e reativações de toda a equipe. Somente o Master desativa porteiros definitivamente, cadastra ou desativa supervisores, altera níveis e consulta a auditoria administrativa. Registrar cada mudança com autor, data, hora e justificativa. Preservar o histórico dos desligados. |
| CU05 | Sistema registra entrada e ocupação no portão | Validar vínculo, elegibilidade e disponibilidade. Duas tentativas simultâneas para a mesma vaga produzem uma ocupação e um aviso de conflito. |
| CU06 | Porteiro registra saída | Encerrar ocupação e liberar vaga na mesma transação. Repetir a saída não duplica o evento. |
| CU07 | Morador consulta painel web no celular | Mostrar total livre, vagas livres por categoria, horário de atualização e número da própria vaga atribuída. Após entrada ou saída confirmada, refletir o novo estado. Se desconectar, indicar dados desatualizados. |
| CU08 | Morador consulta histórico próprio | Filtrar pelo vínculo na data do evento. Trocar identificadores na requisição não revela terceiros. Testar também após transferência de placa. |
| CU09 | Todos os perfis acessam pelo celular conforme suas permissões | Restringir período e campos por cargo. Verificar acesso direto à API, inclusive sem sessão. |
| CU10 | Banco fica indisponível durante operação | Informar falha, não confirmar gravação nem escrever arquivo local. Ao reconectar, consultar estado antes de repetir. |
| CU11 | Porteiro recebe leitura da câmera | Detectar placa, ler caracteres, buscar vínculo ativo no SQL e exibir ficha conforme permissão. Exigir conferência humana. |
| CU12 | Placa ilegível, desconhecida, ambígua ou câmera desconectada | Permitir consulta manual ou encaminhar ao fluxo de visitante. Nunca associar por aproximação nem duplicar eventos por quadros repetidos. |
| CU13 | Porteiro seleciona categoria | Recusar carro em vaga de moto, moto fora da categoria, PNE sem direito e segunda ocupação da mesma placa. |
| CU14 | Equipe acompanha permanência | Testar antes, no limite e após 72 h. Com 73 h, distinguir 1 h excedente do total. |
| CU15 | Porteiro registra táxi ou Uber na entrada | Cadastrar o acesso na hora, sem pré-cadastro. Contar 15 minutos a partir da entrada. Aos 15 minutos ainda está dentro da tolerância. Após esse prazo, sinalizar excesso até registrar a saída. |
| CU16 | Porteiro registra serviço | Exigir prazo positivo definido pelo operador e conferir alerta. |
| CU17 | Porteiro registra serviço público, ambulância, polícia ou Forças Armadas | Sem limite de permanência. Registrar entrada e saída sem contagem regressiva nem alerta de tempo excedido. Não aplicar o prazo de prestadores de serviço. |
| CU18 | Supervisor desativa veículo | Selecionar placa explicitamente. Preservar demais veículos e histórico. Definir tratamento da ocupação ativa. |
| CU19 | Porteiro recebe segundo veículo da unidade | Permitir vários veículos cadastrados. Limitar a ocupação simultânea a um veículo por unidade (bloco e apartamento) e um por CPF. Se qualquer limite for atingido, oferecer CU23 mesmo com vagas livres. |
| CU20 | Porteiro registra entrega | Tolerância de 15 minutos desde a entrada. Testar 15 min exatos sem excesso e 15 min e 1 s com excesso. |
| CU21 | Porteiro registra mudança | Tolerância de 15 minutos desde a entrada, inclusive para caminhão de mudança. Testar os mesmos limites do CU20. |
| CU22 | Porteiro encaminha veículo de visita | Vincular a visita pelo CPF do anfitrião. Se ele já ocupa vaga, permitir 15 minutos de acesso temporário. Aplicar as condições de estacionamento e exceção abaixo. O porteiro orienta o visitante sem exigir aplicativo. Sem vaga, não autorizar estacionamento. |
| CU23 | Porteiro registra acesso temporário do morador | Aplicar por falta de vaga compatível ou por restrição do CU19. Se o morador optar por entrar sem vaga, registrar acesso de 15 minutos sem ocupar vaga nem iniciar as 72 horas. |
| CU24 | Sistema avisa o morador sobre excesso | Se ultrapassar 15 minutos, registrar ocorrência e notificação individual no portal. Não duplicar ao reprocessar. |
| CU25 | Morador consulta conta individual | Acessar a mesma conta individual de leitura com CPF e senha ou com e-mail e senha. Consultar apenas os próprios acessos, horários, notificações e decisões no SQL Server. |
| CU26 | Administração analisa possível multa | Conferir registros, regra aplicável e manifestação do morador. Registrar decisão e motivo. A notificação não gera multa automática. |
| CU27 | Administração encaminha evidências da câmera em fase futura | Preparar relatório e imagens pertinentes. Validar destinatário competente, finalidade, base legal e autorização antes de enviar. Registrar envio e protocolo. |
| CU28 | Porteiro converte acesso temporário em estacionamento | A pedido do morador, durante os 15 minutos, revalidar ambos os limites do CU19, confirmar vaga compatível disponível e converter para estacionamento de até 72 horas sem saída e reentrada. |
| CU29 | Sistema ordena a chegada pelo portão | A primeira passagem elegível tem prioridade para vaga compatível. Identificação manual e por câmera seguem a mesma ordem. Consultar o aplicativo não reserva vaga. |

### CU13 | Lotação das vagas PcD

Quando todas as vagas PcD estiverem ocupadas, o sistema atribuirá automaticamente uma vaga comum disponível ao morador com direito a vaga PcD que chega de carro, sem solicitação adicional ou autorização do supervisor. Respeitar os limites do CU19 e a ordem de chegada do CU29. Se não houver vaga elegível, aplicar o CU23.

Teste de aceitação: com as 15 vagas PcD ocupadas e uma comum livre, registrar a entrada de um morador elegível e primeiro na fila. Conferir a indicação do mesmo número de vaga comum nos dois painéis e a baixa de uma única vaga comum. A regra inversa continua sujeita às restrições abaixo.

### CU13 | Vagas PcD e lotação das vagas comuns

Proposta B para validação: quando todas as vagas comuns estiverem ocupadas, o supervisor poderia autorizar excepcionalmente o uso de vaga PcD. A proposta fica pendente de conferência da sinalização, da destinação oficial de cada vaga e da legislação aplicável. O código pne no banco não comprova a situação física.

Manter o bloqueio para veículo sem credencial exigida em vaga regulamentada. Autorização interna não substitui credencial. Testar o cenário com vagas comuns esgotadas e vaga reservada livre, inclusive com tentativa de autorização pelo supervisor. Oferecer o acesso temporário do CU23 ao morador sem vaga elegível.

Referência: [Código de Trânsito Brasileiro, arts. 2º e 181, XX](https://planalto.gov.br/ccivil_03/leis/l9503compilado.htm).

### CU14 | Retorno após completar 72 horas

O morador deve aguardar 10 minutos após a saída registrada do veículo para voltar a estacionar. Contar da saída efetiva, mesmo que ocorra depois do limite de 72 horas. Ao fim do intervalo, verificar disponibilidade, limites de ocupação e ordem de chegada. Não reservar vaga durante a espera.

Teste de aceitação: se o prazo de 72 horas terminou às 13h50 e a saída ocorreu às 14h00, impedir nova ocupação pelo mesmo veículo às 14h09min59s. Às 14h10, considerar o intervalo cumprido e reavaliar as demais condições.

Ainda a validar: aplicação a saídas antes das 72 horas, troca de veículo e retorno de visitantes.

### CU19 | Testes de aceitação propostos

- Mesmo apartamento, CPFs distintos, um carro estacionado e uma moto chegando com vaga livre. Oferecer 15 minutos, sem atribuir vaga à moto nem alterar o saldo de vagas.
- Mesmo CPF com veículo já estacionado. Impedir nova ocupação mesmo que a unidade informada seja diferente.
- Durante os 15 minutos, manter o bloqueio enquanto qualquer limite estiver atingido. Se a primeira ocupação terminar, permitir a solicitação do CU28 conforme disponibilidade e ordem de chegada. Não reiniciar o prazo ao recusar a conversão.
- Duas solicitações simultâneas para a mesma unidade com vagas distintas devem gerar no máximo uma ocupação. O segundo acesso temporário depende da opção de entrar.

### CU29 | Ordem de chegada e indicação da vaga

1. Registrar a passagem no portão. Identificar pela leitura da placa ou pela consulta do porteiro por placa, CPF ou outro identificador cadastrado. Se houver vários veículos ou resultados, confirmar qual entrou. Preservar a ordem da passagem mesmo se a digitação terminar depois da leitura de outra placa.
2. Na confirmação da entrada, consultar a disponibilidade atual e atribuir uma única vaga compatível conforme a ordem de chegada. Mostrar o número ao porteiro e ao próprio morador. O aplicativo é somente para consulta.
3. Atualizar o total livre e a quantidade por categoria nos dois painéis após cada ocupação ou liberação. Exibir horário da atualização e sinalizar perda de conexão. Revalidar no portão mesmo se o aplicativo mostrava vaga antes da chegada.
4. Se faltar vaga compatível ou houver restrição do CU19, informar o motivo correto e a tolerância de 15 minutos. Se o morador optar por entrar, aplicar CU23 e CU24. Surgindo vaga, respeitar a ordem original dos interessados elegíveis ainda dentro do prazo e manter a confirmação pelo porteiro do CU28. O painel atualizado, por si só, não comprova que o morador leu o aviso.

Testes propostos: com uma vaga comum restante, A passa primeiro e é identificado manualmente, B passa depois e é identificado antes pela câmera. A recebe a vaga. B pode optar pelo acesso temporário. Repetir invertendo os canais. Duas identificações da mesma passagem devem resultar em um único registro. Com duas entradas temporárias válidas, a primeira elegível tem prioridade quando surgir vaga, sem conversão automática.

### CU28 | Conversão sem nova passagem pelo portão

O morador solicita ao porteiro. O portal permanece somente para consulta. A disponibilidade por si só não converte o acesso.

Critérios propostos para implementação e teste:

- Entrada às 14h00 e conversão às 14h10. Preservar a entrada original, registrar horário da conversão, operador e vaga. Contar as 72 horas desde a confirmação da ocupação. Cancelar o alerta das 14h15 e atualizar o histórico individual.
- Revalidar prazo e disponibilidade na confirmação. Se a vaga foi ocupada, manter o acesso temporário e seu prazo original. Não reiniciar o contador.
- Encerrar o temporizador e registrar a ocupação na mesma transação. Repetir a confirmação não deve criar outra ocupação. Não registrar saída física fictícia.

### CU22 | Exceção para visitantes

O CPF informado pertence ao anfitrião. Preservar a titularidade dos veículos do morador e registrar a visita separadamente. A indicação vem do sistema. O visitante não escolhe nem reserva vaga pelo celular.

Critérios propostos para teste: se o CPF não identificar um morador, solicitar conferência antes de prosseguir. Revalidar a vaga ao confirmar a ocupação. Se outra portaria já a ocupou, buscar outra elegível. Registrar a saída e devolver a vaga à disponibilidade. Não expor o CPF na indicação da vaga.

No estacionamento regular, o visitante tem o mesmo limite de permanência do morador, 72 horas a partir do início da ocupação. Testar 72 horas exatas sem excesso e 72 horas e 1 segundo com excesso, conforme CU14.

Quando o anfitrião já ocupa uma vaga, aplicar as seguintes regras, mesmo havendo outra vaga livre.

- A. O visitante pode entrar por até 15 minutos sem ocupar vaga.
- C. Pelo fluxo normal, só pode estacionar após a saída registrada do veículo do anfitrião. O porteiro deve conferir os limites da unidade e do CPF, a ordem de chegada e a disponibilidade de vaga compatível. A saída não reserva a vaga para a visita.
- D. O supervisor pode prorrogar o acesso temporário da visita sem ocupação ou autorizar uma segunda vaga compatível disponível, excepcionalmente, enquanto o anfitrião permanece estacionado. A segunda vaga é uma exceção aos limites do CU19 para essa visita. O supervisor define a duração da prorrogação e, quando autoriza uma segunda vaga excepcional, determina o prazo dessa ocupação. As 72 horas do estacionamento regular não se aplicam automaticamente à segunda vaga. A justificativa é obrigatória nas duas modalidades. A solicitação em análise não concede autorização automática.

Teste proposto: com o anfitrião estacionado e outra vaga livre, registrar a visita sem reduzir a disponibilidade. Se o anfitrião sair no décimo minuto, revalidar as condições antes de atribuir vaga. Contar as 72 horas de estacionamento regular a partir da ocupação. Testar ambas as modalidades com justificativa vazia ou apenas espaços e recusar sem alterar o prazo ou a ocupação. Testar tentativa pelo porteiro sem autorização do supervisor. A prorrogação não reduz o saldo de vagas. A autorização de segunda vaga não cria vaga quando não há disponibilidade. Para auditoria, propõe-se guardar a matrícula do supervisor, a modalidade, a justificativa, o horário e a validade.

A definir com a administração: categorias permitidas e quantidade de prorrogações por visita.

### CU23 a CU27 | Acesso temporário e histórico individual

Prazo contado da entrada registrada pelo servidor. Entrada às 14h00, saída até 14h15 inclusive sem excesso. Às 14h15min01s, se ainda aberto, registrar excesso uma única vez. Comparar sem arredondar. Ao encerrar, conferir o horário efetivo mesmo se a verificação periódica falhou. Preservar a ocorrência após a saída. Nenhum acesso temporário reduz a quantidade de vagas livres.

Proposta de implementação: verificar prazos no servidor mesmo com o portal fechado. Manter o aviso disponível no próximo acesso. Guardar no SQL Server o vínculo individual, veículo, operador, entrada, prazo, saída, ocorrências, notificações e decisões. Testar isolamento de moradores da mesma unidade e retomada após reinício. Definir prazos de retenção por finalidade. Cadastro administrado pela equipe, sem ampliar permissões do morador.

Texto sugerido: “O prazo de 15 minutos para acesso temporário foi ultrapassado. A ocorrência será analisada pela administração e poderá resultar em multa conforme o regulamento do condomínio.”

A foto de entrada isolada não comprova o excesso. Conferir saída, eventuais falhas de registro e identificação do veículo. Não encaminhar o cadastro integral por padrão. Até identificar a regra da convenção, o procedimento de revisão e o órgão competente, manter multa e encaminhamento externo pendentes de análise. Referências: [Código Civil, art. 1.334, IV](https://www2.camara.leg.br/legin/fed/lei/2002/lei-10406-10-janeiro-2002-432893-normaatualizada-pl.html) e [ANPD, princípio da necessidade](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-poder-publico-anpd-versao-final.pdf#page=25).

A conversão solicitada ao porteiro está prevista no CU28.

### Teste obrigatório de permissão para CU07, CU08 e CU25

Com uma sessão válida de morador, verificar que a interface oferece apenas consultas. Tentar diretamente pela API reservar, estacionar, liberar, cadastrar, editar e excluir dados nas rotas existentes. Exigir HTTP 403 para operações protegidas pelo perfil e confirmar que os registros operacionais permanecem inalterados. Repetir mesmo com identificadores do próprio morador.

## Ordem de entrega

1. Auditar regras atuais, testes documentados e versões. Comparar a pasta local com a branch main de andjpython/Estacionamento-Rotativo antes de integrar mudanças. Publicar por etapa em branch de revisão, sem dados reais, senhas ou backups.
2. Ensaiar restauração em cópia isolada. Conferir esquema, chaves, órfãos, duplicidades e ocupações. Conciliar SQL e arquivos legados por entidade e registrar divergências. Preservar originais até validação. Substituir save_all por operações transacionais pontuais e remover fallback. Testar CU05, CU06 e CU10.
3. Implementar identidade, permissões e cadastro (CU01 a CU04). Hoje services/auth_service.py define MASTER e SUPERVISOR e routes/funcionarios_routes.py mantém presença em memória. Unificar a autorização antes de abrir acesso móvel.
4. Disponibilizar painel web autenticado via HTTPS (CU07 a CU09). Separar a consulta de disponibilidade da ficha operacional. A rota atual /vagas-completas inclui dados pessoais. Testar com duas contas distintas e conferir o conteúdo da resposta HTTP.
5. Pilotar CU11 e CU12 após as etapas anteriores. Começar com fotos de placas fictícias enviadas por Bluetooth ao computador. Medir tempo de transferência, tempo de resposta, leituras exatas, associações erradas e falhas em diferentes ângulos e condições de luz. Validar reconexão. Vídeo contínuo depende de teste no equipamento. Definir metas antes da implantação.

## Limites da câmera

Uma placa identifica o cadastro vinculado ao veículo. A identidade do condutor exige conferência. O piloto não aciona o portão. Proposta de exibição inicial para a portaria limitada a nome, unidade, veículo e situação do vínculo. Definir acesso à ficha completa, retenção de imagens e licença do modelo antes do uso real.

Referências técnicas para o piloto: [Ultralytics, detecção e leitura OCR](https://docs.ultralytics.com/guides/ocr) e [Android, transferência Bluetooth](https://developer.android.com/develop/connectivity/bluetooth/transfer-data).
