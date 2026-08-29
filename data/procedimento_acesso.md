PROCEDIMENTO DE SOLICITAÇÃO DE ACESSO A SISTEMAS CORPORATIVOS
Documento: NOR-TI-042
Área Responsável: Tecnologia da Informação (TI) / Segurança da Informação
Data de Emissão: Agosto de 2026
Público-Alvo: Todos os colaboradores, estagiários e prestadores de serviço (terceiros) do Grupo Moura.

1. Objetivo
Este documento estabelece as diretrizes e os procedimentos operacionais padrão para a solicitação, aprovação, concessão e revogação de acessos aos sistemas corporativos, rede e infraestrutura tecnológica do Grupo Moura. O objetivo é garantir a integridade, confidencialidade e disponibilidade das informações, em conformidade com a Lei Geral de Proteção de Dados (LGPD) e com o Princípio do Menor Privilégio (PoLP - Principle of Least Privilege).

2. Escopo
As regras aqui dispostas aplicam-se a todos os sistemas gerenciados pela TI, incluindo, mas não se limitando a:

Rede corporativa e VPN;

E-mail corporativo (Microsoft 365 / Google Workspace);

Sistemas ERP (SAP, Oracle, etc.) e CRM;

Bancos de dados e servidores de arquivos;

Sistemas desenvolvidos internamente.

3. Fluxo de Aprovação de Acessos
Nenhum acesso a sistemas corporativos é concedido sem o devido registro e aprovação. O processo de solicitação deve seguir estritamente o fluxo abaixo:

Abertura do Chamado: O colaborador, ou seu gestor imediato, deve acessar o Portal de Serviços de TI (MouraTech IT) e abrir um ticket na categoria "Gestão de Identidade > Solicitação de Acesso".

Justificativa de Negócio: É obrigatório preencher o campo de justificativa, detalhando o motivo pelo qual o acesso é necessário para a execução das atividades laborais do solicitante.

Aprovação do Gestor Imediato: O sistema enviará automaticamente um alerta para o gestor direto do solicitante, que deverá aprovar ou reprovar o pedido com base na necessidade da função.

Aprovação do Data Owner (Dono da Informação): Para sistemas classificados como "Críticos" ou que contenham dados sensíveis (ex: Folha de Pagamento, Faturamento, Banco de Dados de Clientes), o fluxo exigirá uma segunda aprovação do gerente da área responsável por aquele sistema.

Provisionamento: Após todas as aprovações sistêmicas, a equipe de Governança de TI ou o script de automação (IAM) fará a criação do usuário e a atribuição dos perfis de acesso.

Notificação: O usuário receberá em seu e-mail alternativo ou via gestor as credenciais provisórias de primeiro acesso.

4. Acordos de Nível de Serviço (SLA) para Atendimento
Os prazos de atendimento (SLA) passam a contar a partir do momento em que todas as aprovações necessárias (Gestor e Data Owner) são concluídas no portal.

A TI do Grupo Moura compromete-se com os seguintes prazos máximos para provisionamento:

Acessos Básicos (Rede, E-mail, Pacote Office): Até 24 horas úteis.

Acessos Padrão (ERP módulos operacionais, CRM, Intranet): Até 48 horas úteis.

Acessos Críticos / Privilegiados (Bancos de Dados, Servidores, Módulos Financeiros): Até 72 horas úteis.

Desligamento / Revogação de Acesso (Offboarding): Imediato (máximo de 4 horas) após a notificação do setor de Recursos Humanos.

Nota: Solicitações marcadas como "Urgência Operacional" exigem a aprovação de um Diretor da área solicitante para que a TI realize o "fura-fila", reduzindo o SLA para 4 horas.

5. Regras para Criação de Senhas Fortes
A senha é de uso pessoal, intransferível e representa a identidade digital do colaborador no Grupo Moura. É expressamente proibido compartilhar senhas com colegas, gestores ou equipe de suporte.

No primeiro acesso, e a cada renovação obrigatória, a nova senha deverá cumprir todos os requisitos de complexidade abaixo:

Comprimento mínimo: 12 (doze) caracteres.

Composição: Deve conter, obrigatoriamente:

Pelo menos uma letra maiúscula (A-Z);

Pelo menos uma letra minúscula (a-z);

Pelo menos um número (0-9);

Pelo menos um caractere especial (ex: @, #, !, $, %, &, *).

Restrições de conteúdo: A senha não pode conter o nome, sobrenome, data de nascimento do colaborador, sequências lógicas (1234, abcd) ou o nome "Moura".

Histórico: O sistema impede a reutilização das últimas 5 (cinco) senhas cadastradas.

Validade: As senhas expiram automaticamente a cada 90 (noventa) dias. O sistema emitirá alertas de expiração faltando 14, 7 e 1 dia para o vencimento.

Duplo Fator de Autenticação (MFA): A configuração do Microsoft Authenticator ou Google Authenticator no smartphone corporativo/pessoal é obrigatória para todos os acessos externos à rede da empresa.

6. Bloqueio de Conta e Procedimento de Desbloqueio
Como medida de segurança contra ataques de força bruta ou acessos indevidos, as contas de rede (Active Directory) estão sujeitas a bloqueio automático.

6.1. Motivos para Bloqueio
O sistema bloqueará a conta imediatamente após 5 (cinco) tentativas consecutivas de acesso com senha incorreta.

Acesso simultâneo detectado em localizações geográficas impossíveis (ex: login em São Paulo e, 5 minutos depois, na Europa).

Inatividade da conta por mais de 45 dias corridos (em casos de licença ou férias prolongadas, a conta é suspensa preventivamente).

6.2. O que fazer em caso de bloqueio?
Caso o colaborador tenha sua conta bloqueada, ele deve seguir os passos de acordo com a situação:

Desbloqueio Automático (Self-Service):

Acesse o Portal de Redefinição de Senha (SSPR) através da tela de login do Windows ou pelo celular.

Insira seu e-mail corporativo e clique em "Esqueci minha senha" ou "Desbloquear conta".

Valide sua identidade utilizando o aplicativo de Autenticação (MFA) ou através do código enviado por SMS para o telefone cadastrado no RH.

Atendimento via Help Desk:

Se o colaborador não conseguir utilizar o portal de autoatendimento, deverá ligar para o telefone da Central de Serviços de TI: (XX) XXXX-XXXX (Ramal 4040).

Por questões de segurança, a equipe de Service Desk fará a validação da identidade solicitando matrícula, CPF, nome da mãe e confirmação do gestor direto antes de realizar o desbloqueio ou reset manual de senha.

7. Responsabilidades do Usuário
O colaborador é integralmente responsável por todas as ações realizadas sistemicamente com seu usuário e senha. É dever do usuário:

Bloquear a tela do computador (Atalho: Windows + L) sempre que se ausentar de sua mesa, mesmo que por breves instantes.

Não anotar senhas em post-its, cadernos ou arquivos de texto sem criptografia no computador.

Reportar imediatamente à equipe de Segurança da Informação qualquer suspeita de que sua senha foi comprometida ou uso indevido de sua conta.

Documento fictício criado exclusivamente para compor a base de conhecimento do desafio técnico de Inteligência Artificial do Grupo Moura.