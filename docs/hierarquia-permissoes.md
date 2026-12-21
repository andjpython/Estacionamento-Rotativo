# Fase 1 · Etapa 1.4 | Hierarquia e permissões

Versão 0.30. Revisão estática do servidor local. Nenhum login, alteração de cadastro ou teste no banco foi realizado nesta etapa.

## Etapa 1.4 | Decisões aprovadas na versão 0.30

| Item | Regra | Teste de aceitação proposto |
|---|---|---|
| 1B | Master e supervisor podem encerrar sessão esquecida de porteiro com justificativa obrigatória. | Recusar sem motivo e registrar autor, operador, horário e justificativa. |
| 2B | O supervisor suspende e reativa porteiros. O Master gerencia suspensões e reativações de toda a equipe. | Impedir o supervisor de reativar outro supervisor. Preservar a distinção entre suspensão e desligamento. |
| 3B | O supervisor pode substituir o porteiro com credencial própria e auditoria. | Atribuir as operações ao supervisor que as executou. |
| 4C | Todos os perfis acessam pelo celular conforme as permissões do cargo. | Manter o morador em modo de consulta e conferir as permissões na API. |
| 5A | Enviar a senha provisória automaticamente ao e-mail cadastrado da equipe. | Exigir troca no primeiro acesso. |
| 6B | Na perda do e-mail ou celular, exigir identificação presencial e validação administrativa. | Recusar recuperação excepcional sem validação. Registrar responsável e decisão. |

## CU03 | Autenticação aprovada para a equipe

Porteiro, supervisor e Master entram com matrícula e senha individual, sem 2FA obrigatório. Recusar matrícula isolada e senha incorreta sem abrir sessão ou turno. Validar os três perfis separadamente.

No cadastro de cada funcionário, o sistema gera automaticamente uma senha provisória. No primeiro acesso, exigir a troca antes de liberar as funções do cargo. Testar os três perfis. Se a troca for interrompida, manter a exigência. Após a troca, recusar a senha provisória e aceitar a nova senha. O envio é automático pelo e-mail cadastrado.

## O que já foi decidido

O morador tem acesso individual de consulta. O porteiro registra a movimentação e orienta o visitante. O supervisor decide o prazo de uma prorrogação ou de uma segunda vaga de visita, com justificativa obrigatória. A autorização de exceção do CU22 não se estende a vagas PcD.

### CU03 | Encerramento do turno

O porteiro encerra manualmente o próprio turno. O horário da escala e a inatividade não encerram o turno. A suspensão de credenciais continua bloqueando operações. Testar se a saída registra operador e horário uma única vez, encerra a sessão operacional e mantém as ocupações dos veículos.

### CU03 | Recuperação de senha da equipe

Exigir e-mail no ato do cadastro de porteiro, supervisor e Master. Em caso de senha esquecida, a recuperação é automática pelo e-mail cadastrado. Em caso de perda de acesso ao e-mail ou ao celular, a recuperação exige identificação presencial e validação administrativa. O login continua por matrícula e senha.

Critérios propostos para validação: recusar e-mail ausente ou inválido, confirmar a titularidade antes de habilitar recuperação e enviar um link temporário de uso único para o endereço confirmado. Testar expiração, reutilização e conta suspensa. Redefinir a senha não deve reativar a conta. Planejar a atualização dos registros existentes sem inventar endereços.

## CU25 | Autenticação do morador

E-mail obrigatório no cadastro. O morador entra com CPF e senha ou com e-mail e senha. Ambos os caminhos devem abrir a mesma conta individual de consulta. Testar senha incorreta nos dois caminhos e isolamento entre moradores da mesma unidade.

## Gestão de funcionários aprovada para desenvolvimento

| Ação | Master | Supervisor | Porteiro | Morador |
|---|---|---|---|---|
| Cadastrar porteiro | Sim | Sim | Não | Não |
| Editar porteiro | Sim | Sim | Não | Não |
| Suspender temporariamente ou reativar porteiro | Sim | Sim | Não | Não |
| Desativar porteiro definitivamente | Sim | Não | Não | Não |
| Cadastrar, suspender ou reativar supervisor | Sim | Não | Não | Não |
| Desativar supervisor | Sim | Não | Não | Não |
| Alterar níveis hierárquicos | Sim | Não | Não | Não |
| Consultar auditoria administrativa | Sim | Não | Não | Não |

Cada alteração administrativa exige justificativa e registro no SQL Server de responsável, funcionário afetado, ação, data e horário. A desativação definitiva bloqueia o acesso e preserva o histórico por desativação lógica. Editar um cadastro não permite alterar o nível hierárquico ou desativar o funcionário por outro caminho.

Testar suspensão com sessão aberta, recusa de alteração sem justificativa, impedimento de desativação definitiva pelo supervisor e preservação do histórico após desligamento. Distinguir histórico operacional do turno de auditoria administrativa.

## Matriz operacional proposta para validação

Cada cargo recebe apenas as funções indicadas. Não pressupor que o nível superior execute o trabalho do porteiro. Um traço indica ausência de permissão proposta. A gestão de funcionários segue a matriz aprovada acima.

| Ação | Morador | Porteiro | Supervisor | Master |
|---|---|---|---|---|
| Ver vagas disponíveis | Sim | Sim | Sim | Sim |
| Consultar histórico | Próprio | Turno | Supervisão | Auditoria |
| Identificar veículo, registrar entrada, saída ou conversão | — | Sim | Em substituição com credencial própria | — |
| Solicitar exceção de visita | — | Sim | — | — |
| Autorizar exceção de visita | — | — | Com motivo e prazo | — |
| Corrigir dados na origem do condomínio | — | — | A definir | A definir |
| Manter vínculos de veículos | — | — | Proposto | A definir |
| Apagar histórico de auditoria | — | — | — | — |

Atribuição de multas e envio de imagens continuam pendentes de definição. Não conceder essas ações automaticamente a nenhum perfil.

## Diferenças entre código e proposta

| Evidência local | Situação atual | Critério de aceitação proposto |
|---|---|---|
| routes/funcionarios_routes.py, linhas 18 a 42 | A abertura do turno usa matrícula e presença em memória. | Exigir senha individual além da matrícula. Testar encerramento de turno e suspensão em todos os processos. |
| services/auth_service.py e utils/auth.py | A administração usa matrícula, senha e perfis MASTER e SUPERVISOR. A verificação de cargo consulta a sessão. | Confirmar que suspensão ou mudança de cargo vale na próxima operação, inclusive em sessão aberta. |
| routes/funcionarios_routes.py, linhas 72 a 84, e services/funcionario_service.py, linhas 72 a 111 | O cadastro aceita supervisor como solicitante e também como perfil de destino. Não há restrição por nível do solicitante nesse serviço. A desativação pela rota de remoção exige Master. | Rejeitar cadastro de supervisor por supervisor e permitir a gestão de porteiros apenas no escopo aprovado. |
| app.py e routes/veiculos_routes.py | A consulta detalhada de vagas inclui dados do morador. Parte das consultas não apresenta controle de perfil na rota. | Separar totais de vagas da ficha operacional. Conferir respostas sem sessão e com dois moradores distintos. |
| routes/acesso_externo_routes.py | A entrada e saída exigem operador. As consultas de ativos e irregulares não exibem a mesma verificação. | Restringir a consulta à equipe autorizada e limitar campos e período. |
| routes/veiculos_routes.py | Cadastro e remoção de veículos combinam perfil administrativo com sessão de operador. | Testar substituição com identificação do supervisor e registro do turno. |
| CU22 | A autorização excepcional é requisito futuro. | Recusar aprovação pelo porteiro ou sem justificativa e prazo. Registrar autor, visita, motivo e validade. |

## Como validar

Usar contas fictícias para dois moradores da mesma unidade, dois porteiros, um supervisor e um Master. Verificar a tela e a resposta do servidor para cada ação permitida e negada. Em caso de recusa, conferir que não houve alteração operacional. Registrar resultado, data e responsável. Estes testes ainda não foram executados.

## Decisões em aberto

1. Como definir o prazo de uma suspensão temporária?
2. Como registrar o início e o fim da substituição?
3. Quais dados e períodos cada cargo pode consultar pelo celular?
4. Quem realiza a validação presencial e como encerrar sessões em aparelhos perdidos? Como recuperar a conta do único Master caso ele perca o acesso?
