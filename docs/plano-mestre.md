# Plano mestre • Estacionamento Rotativo

Versão 0.33 · 6 fases · 38 etapas

Com a publicação da etapa 1.8, o plano contabiliza **7 entregas concluídas, 1 parcial e 30 pendentes**. A contagem mede entregas documentadas. O esforço de implementação, testes e implantação varia entre as etapas.

## Fase 1 · Engenharia de requisitos e arquitetura

| Etapa | Entrega | Situação |
|---|---|---|
| 1.1 | [Arquitetura atual](arquitetura.md) | Concluída |
| 1.2 | [29 casos de uso](casos-de-uso.md) | Levantamento concluído |
| 1.3 | [Auditoria das regras](conferencia-regras.md) | Parcial |
| 1.4 | [Hierarquia e permissões](hierarquia-permissoes.md) | Definições principais concluídas |
| 1.5 | [Auditoria do banco local](auditoria-banco.md) | Concluída no ambiente local |
| 1.6 | [Avaliação tecnológica](etapa16/modernizacao.md) | Concluída em ambiente isolado |
| 1.7 | [Arquitetura proposta e oito diagramas](etapa17/README.md) | Concluída |
| 1.8 | Consolidação, validação dos arquivos e publicação em branch de revisão | Entrega desta versão |

### O que falta validar

Usar o [roteiro preliminar](roteiro-validacao-preliminar.md) para registrar, por caso, a resposta da administração, a fonte da regra, as exceções, o responsável e a data. Concluir 1.3 após confrontar as respostas com o comportamento observado e registrar um teste para cada divergência.

- **Ocupação.** Confirmar a espera após saída antecipada, sua aplicação a visitas e trocas de veículo, o prazo para aceitar uma vaga e os critérios de desempate.
- **Acessibilidade.** Conferir as 15 posições cadastradas como PcD e a sinalização. Manter a exigência de credencial nas vagas regulamentadas.
- **Acessos.** Validar categorias para visitas, quantidade de prorrogações, locais de parada e exceções para serviços.
- **Contas e avisos.** Resolver e-mails compartilhados, responsáveis pela recuperação presencial e horários das notificações. A sequência preventiva ainda é proposta.
- **Dados e evidências.** Confirmar o sistema oficial, a interface autorizada, o tratamento dos conflitos cadastrais, a retenção e os responsáveis por analisar ocorrências e autorizar qualquer encaminhamento.

## Fases 2 a 6 · Entregas pendentes

| Etapa | Trabalho | Evidência esperada |
|---|---|---|
| 2.1 | Ambiente de desenvolvimento | Cópia SQL isolada, sem dados reais, com instruções reproduzíveis |
| 2.2 | Python e dependências | Instalação limpa, verificação de dependências e testes de regressão |
| 2.3 | Arquitetura Flask | Separação de rotas, serviços e persistência com contratos preservados |
| 2.4 | Regras de negócio | Testes de limites, fila, horários, conversão e exceções |
| 2.5 | APIs REST | Contratos de entrada, respostas, permissões e repetição de eventos |
| 2.6 | Erros e registros | Falhas rastreáveis sem dados pessoais nos registros de diagnóstico |
| 2.7 | Testes automatizados | Suíte repetível com resultados por caso |
| 3.1 | Backup e restauração | Restauração independente verificada antes de migrar |
| 3.2 | Normalização e reestruturação | Migrações incrementais e conciliação de chaves e vínculos |
| 3.3 | Retirada dos arquivos JSON | Aplicação funcional sem arquivos operacionais e sem gravação alternativa em falhas |
| 3.4 | Transações e concorrência | Duas portarias disputam uma vaga sem dupla ocupação |
| 3.5 | Autenticação e recuperação | Testes de primeiro acesso, troca e recuperação |
| 3.6 | Perfis e auditoria | Verificação de permissões na API e histórico preservado |
| 3.7 | Integração cadastral | Sincronização de teste com interface autorizada |
| 4.1 | Identidade visual | Componentes responsivos e acessíveis |
| 4.2 | Painel Master | Gestão de credenciais e auditoria conforme matriz |
| 4.3 | Painel do supervisor | Exceções com motivo, prazo e operador identificados |
| 4.4 | Painel da portaria | Entrada, atribuição, saída e substituição de turno |
| 4.5 | Portal móvel do morador | Consulta individual e isolamento entre moradores |
| 4.6 | Atualização e notificações | Reconexão e ausência de avisos duplicados |
| 5.1 | Piloto por Bluetooth | Envio de fotos fictícias e registro de latência |
| 5.2 | Detecção com YOLO | Avaliação em diferentes condições de captura |
| 5.3 | Leitura por OCR | Taxa de acerto da placa completa e revisão de erros |
| 5.4 | Integração com a portaria | Identificação manual e automática preservam a mesma ordem |
| 5.5 | Evidências de ocorrências | Revisão humana, acesso restrito e protocolo de envio autorizado |
| 6.1 | Testes funcionais e de integração | Matriz de resultados por caso |
| 6.2 | Desempenho e segurança | Medições sob carga e validação das permissões |
| 6.3 | Homologação | Aceite dos usuários e registro das pendências |
| 6.4 | Servidor de produção | HTTPS, monitoramento e restauração ensaiada |
| 6.5 | Implantação e treinamento | Manual, plano de reversão e responsáveis definidos |

## Transição para 2.1

A cópia SQL auditada e a aplicação existente na branch principal têm versões diferentes. Comparar os arquivos por módulo antes de incorporar código. Separar dados legados, segredos e cópias de segurança do repositório. Revisar os arquivos de dados já rastreados antes de novas publicações de código.

Usar dados sintéticos para o primeiro ambiente. A atualização de bibliotecas não corrigiu o desvio de três horas. Reproduzir o problema antes de corrigir a gravação das datas. Não executar a recriação de tabelas da instalação antiga contra uma base com dados a preservar.
