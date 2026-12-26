# Arquitetura proposta | Etapa 1.7 · v0.32

Abrir index.html em um navegador. O painel contém todos os diagramas e fontes. Para editar, alterar os arquivos .puml, gerar novamente com PlantUML 1.2025.4 em SVG e executar gerar.py com Python 3.

## 01 · Casos de uso
O morador consulta. O porteiro opera. O supervisor autoriza exceções e pode assumir o turno com a própria credencial. O Master administra perfis. A competência para multas e envio externo ainda precisa de validação.

[Vetor](01-casos.svg) · [Fonte](01-casos.puml)

## 02 · Classes
O vínculo residencial identifica a unidade no momento da entrada. A política avalia elegibilidade e ordem. Acesso temporário e ocupação são registros distintos. Uma visita mantém o vínculo com o anfitrião sem transferir a propriedade do veículo.

[Vetor](02-classes.svg) · [Fonte](02-classes.puml)

## 03 · Sequência
O registro da passagem antecede a identificação. A confirmação deve ser idempotente, ou seja, repetir uma requisição não pode ocupar outra vaga. Se a conexão cair, consultar o resultado pelo identificador antes de tentar novamente.

[Vetor](03-sequencia.svg) · [Fonte](03-sequencia.puml)

## 04 · Atividades
Uma vaga por unidade e por CPF. Uma vaga comum disponível pode atender o carro do morador PcD quando a categoria reservada estiver lotada. O sentido inverso exige credencial válida. Repetir a verificação de conversão durante os 15 minutos sem reiniciar o prazo.

[Vetor](04-atividade.svg) · [Fonte](04-atividade.puml)

## 05 · Entidades e relações
PK identifica a linha, FK aponta para outra entidade e UQ indica unicidade. Um círculo indica participação opcional e o pé de galinha permite vários registros. Preservar os índices de vaga e veículo ativos e controlar a exceção de visita por autorização vinculada.

[Vetor](05-entidades.svg) · [Fonte](05-entidades.puml)

## 06 · Componentes
A portaria e o portal compartilham as regras do servidor. A gravação do evento e da ocupação deve ocorrer na mesma transação. O verificador deve retomar avisos pendentes sem duplicá-los. A interface com o cadastro oficial permanece em aberto.

[Vetor](06-componentes.svg) · [Fonte](06-componentes.puml)

## 07 · Implantação
Proposta de homologação com Python 3.15.3, Flask 3.1.3 e Waitress 3.0.2. Somente o servidor acessa o SQL. A disponibilidade depende de testes de carga, restauração e comunicação segura. Não há implantação pública nesta etapa.

[Vetor](07-implantacao.svg) · [Fonte](07-implantacao.puml)

## 08 · Câmera e OCR
Começar com fotos fictícias via Bluetooth. Medir acerto da placa inteira, tempo de resposta e falsas associações. A placa identifica o cadastro, sem comprovar quem dirige. O piloto não abre o portão. O envio de evidências depende de validação administrativa e legal.

[Vetor](08-camera.svg) · [Fonte](08-camera.puml)
