# Roteiro preliminar de validação com o condomínio

Base de trabalho da versão 0.30. Preparar o relatório final após concluir o levantamento. As regras citadas descrevem a proposta em desenvolvimento e aguardam validação do condomínio. Usar exemplos fictícios.

Responsável e função ____________________   Data __________   Versão do regulamento __________

Para cada item, registrar a prática esperada, eventuais exceções e o trecho do regulamento ou decisão que fundamenta a resposta. Deixar como pendente o que exigir consulta.

Na revisão final, confrontar as respostas da administração, da portaria e dos moradores. Registrar divergências e atualizar os casos de uso e testes afetados antes da implementação.

## CU01

Qual sistema mantém o cadastro oficial? Qual é o banco e sua versão? Quais campos podem ser compartilhados e com que frequência ocorre a sincronização? Existe API, consulta de leitura ou exportação? Qual identificador é estável? Como receber alterações de unidade e desligamentos? Quem resolve CPF duplicado, e-mail ausente ou compartilhado e cadastro sem veículo?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU02

Na troca de titular de uma placa, como conferir o vínculo e preservar o histórico de cada pessoa?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU03

Porteiro, supervisor e Master usam matrícula e senha individual. O sistema gera a senha provisória e exige a troca no primeiro acesso. O e-mail é obrigatório no cadastro e será usado para recuperação automática da senha. Na perda de acesso ao e-mail ou ao celular, a recuperação exige identificação presencial e validação administrativa. Quem valida e registra a decisão? A primeira senha é enviada por e-mail. Como tratar falha na entrega? O porteiro encerra o turno manualmente. Master e supervisor podem encerrar sessões esquecidas com justificativa. Como registrar a substituição pelo supervisor com credencial própria? O que deve ocorrer com uma sessão aberta quando a credencial é suspensa?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU04

A matriz prevê cadastro, edição e suspensão temporária de porteiros pelo Master e pelo supervisor. Somente o Master pode desativar porteiros definitivamente, cadastrar ou desativar supervisores, alterar níveis e consultar a auditoria administrativa. O supervisor reativa porteiros e o Master gerencia a suspensão e reativação de toda a equipe. Como definir a duração? Como verificar a justificativa e a preservação do histórico? Que ações cabem ao porteiro, supervisor e administrador? Quem autoriza mudanças de cargo e revisa essas alterações?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU05

Ao registrar a passagem, como a portaria e o morador devem receber o número da vaga? O que fazer se ela estiver fisicamente ocupada?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU06

Qual evento libera a vaga? Como corrigir uma saída esquecida ou registrada por engano e identificar quem fez a correção?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU07

O painel de consulta deve exibir o total livre, as quantidades por categoria e a própria vaga. Qual atraso é aceitável? Como informar que a conexão caiu?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU08

No histórico individual de leitura, quais informações devem aparecer sobre uma visita vinculada ao morador? Por quanto tempo?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU09

Todos os perfis têm acesso móvel conforme as permissões. Que dados e períodos cada cargo da equipe pode consultar pelo celular, inclusive fora do turno?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU10

Se o sistema sair do ar, como a portaria deve proceder? Quem confere os registros quando o serviço voltar?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU11

Ao reconhecer uma placa, quais dados a portaria precisa ver e como confirma que o condutor está autorizado?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU12

Se a leitura falhar ou houver mais de um veículo no cadastro, como confirmar a identificação sem perder a ordem de chegada?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU13

O cadastro registra 15 vagas comuns, 15 PcD e 15 de moto. A numeração e os locais correspondem à sinalização? Com as vagas PcD lotadas, o sistema indica automaticamente uma vaga comum disponível ao morador elegível. Como proceder se essa vaga não atender às necessidades de acessibilidade do morador? Quais das 15 vagas PcD são oficialmente reservadas e sinalizadas? Há vagas comuns cadastradas incorretamente? Como validar a credencial e delimitar a atuação do supervisor quando as comuns estiverem lotadas?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU14

Quais avisos manter antes do vencimento das 72 horas (24 h, 12 h, 6 h, 1 h e 15 min)? Quem recebe os avisos em caso de visita? O que fazer se o celular estiver desconectado? Quando começam as 72 horas? O que acontece ao ultrapassá-las? Após completar 72 horas, a espera para estacionar novamente é de 10 minutos desde a saída registrada. O intervalo também vale para saídas antecipadas e visitantes? Se o morador trocar de veículo, a restrição acompanha a placa, o CPF ou a unidade?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU15

Para táxi e Uber, o cadastro ocorre na entrada e a tolerância é de 15 minutos. Quais dados registrar? A mesma regra vale para moto por aplicativo?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU16

Quem estabelece o prazo de um prestador particular? Como tratar prorrogação ou encerramento antecipado?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU17

Quais serviços públicos têm acesso sem limite de tempo? Como identificar ambulância, polícia, bombeiros e Forças Armadas sem atrasar atendimentos?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU18

Se o veículo ainda estiver estacionado quando o cadastro for desativado, quem resolve a ocupação e como registra a saída?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU19

Já há um carro da unidade estacionado e chega uma moto de outro CPF. A regra atual permite só 15 minutos. Em quais situações, se houver, o condomínio prevê exceção aos limites por unidade e por CPF?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU20

Durante os 15 minutos de entrega, onde o veículo pode parar? Quem deve autorizar o acesso?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU21

Uma mudança ultrapassa os 15 minutos previstos. Qual procedimento a portaria deve seguir? Há local e horários próprios?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU22

O anfitrião está estacionado. A visita entra por 15 minutos sem ocupar vaga. Se ele sair, como a portaria confirma o vínculo, a categoria e o início das 72 horas? Se ele permanecer, o supervisor pode prorrogar o acesso temporário ou liberar uma segunda vaga disponível, sempre com justificativa obrigatória. Em quais situações cabe cada medida? O supervisor define a duração da prorrogação mediante justificativa. Quantas prorrogações podem ser concedidas por visita? O supervisor também define o prazo da segunda vaga mediante justificativa. Como informar esse prazo ao anfitrião e ao visitante? Como registrar e revisar as decisões?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU23

Sem vaga compatível ou com o limite já atingido, como informar e registrar a escolha do morador de entrar por 15 minutos?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU24

O que deve constar no aviso de excesso? Como o morador toma ciência se estiver sem conexão ou com o aplicativo fechado?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU25

O cadastro exige e-mail. O morador usa CPF e senha ou e-mail e senha. Como tratar famílias que compartilham o mesmo endereço de e-mail? Como ativar, recuperar e encerrar a conta individual? Quem mantém os dados corretos se o morador só tem acesso de leitura?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU26

Qual trecho do regulamento prevê a penalidade? Quem analisa a ocorrência, recebe a contestação e registra a decisão? Como tratar falha na leitura de saída?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU27

Em que situações cabe encaminhar imagens, a quem e com qual fundamento? Quem autoriza, quais dados são necessários e quando as imagens devem ser descartadas?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU28

Se surgir uma vaga aos 10 minutos e os limites permitirem, como confirmar a conversão sem nova passagem? De qual instante contar as 72 horas?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________

## CU29

Se o primeiro veículo for identificado manualmente e o segundo pela câmera, como registrar a ordem da passagem? Quanto tempo o primeiro elegível tem para aceitar uma vaga liberada?

[ ] Confirmar proposta   [ ] Ajustar   [ ] Pendente   [ ] Não se aplica

Resposta e exceções __________________________________________

Fundamento e responsável pela validação ________________________


## Validação técnica da base de dados

Consultar as cinco perguntas da [auditoria de banco, seção 9](auditoria-banco.md). Registrar responsável e evidência para cada resposta. Não anexar dados pessoais ao questionário.
