🔐 Laboratório de CyberSecurity — Kali Linux e Medusa

📌 Descrição do projeto

Este projeto foi desenvolvido com o objetivo de aprofundar os conhecimentos em segurança da informação, estudando vulnerabilidades relacionadas à autenticação, ataques de força bruta, Password Spraying, enumeração de serviços e medidas de mitigação.

O ambiente foi configurado utilizando máquinas virtuais no Oracle VirtualBox, permitindo a realização de atividades práticas em uma rede controlada.

🎯 Objetivos

- Configurar um ambiente virtual de CyberSecurity.
- Identificar portas e serviços utilizando Nmap.
- Compreender o funcionamento do Medusa.
- Criar e organizar wordlists.
- Estudar mecanismos de autenticação FTP, Web e SMB.
- Simular tentativas de autenticação e Password Spraying.
- Analisar vulnerabilidades e medidas preventivas.
- Documentar os resultados obtidos.

🛠️ Tecnologias e ferramentas

- Kali Linux
- Metasploitable 2
- Oracle VirtualBox
- Nmap
- Medusa
- DVWA
- SMB
- Python
- Git
- GitHub

🖥️ Configuração do ambiente

O laboratório foi composto por duas máquinas virtuais:

Máquina| Finalidade
Kali Linux| Auditoria e testes de segurança
Metasploitable 2| Ambiente propositalmente vulnerável

As máquinas foram conectadas por uma rede Host-only, permitindo a comunicação em um ambiente controlado.

🔎 Escaneamento e enumeração

Foi realizado um escaneamento utilizando o Nmap para identificar os serviços disponíveis no Metasploitable 2.

Resultados obtidos

Porta| Serviço| Situação
21| FTP| Aberta
80| HTTP| Aberta
139| NetBIOS| Aberta
445| SMB| Aberta

O resultado completo está disponível em "resultados/nmap.txt" (resultados/nmap.txt).

📋 Criação de wordlists

Foram desenvolvidas listas de usuários e senhas fictícias para demonstrar os conceitos relacionados às auditorias de autenticação.

Os arquivos estão disponíveis na pasta "wordlists" (wordlists/).

🔑 Cenário 1 — FTP e Medusa

O serviço FTP foi identificado na porta 21, utilizando a versão vsftpd 2.3.4.

O estudo abordou o funcionamento do Medusa e os riscos associados à utilização de senhas fracas em serviços de autenticação.

A disponibilidade do serviço foi comprovada pelo escaneamento Nmap. O resultado específico da auditoria de autenticação FTP não está documentado nos arquivos de resultados disponibilizados.

🌐 Cenário 2 — Autenticação Web

A disponibilidade do ambiente DVWA foi verificada por meio de uma requisição HTTP, que retornou o código 302 e redirecionamento para a página de login.

Para compreender o funcionamento das tentativas de autenticação, foi desenvolvido um script Python de simulação local.

Resultado da simulação

- Primeira tentativa: acesso negado.
- Segunda tentativa: acesso negado.
- Terceira tentativa: sucesso.

Implementação de proteção

Uma segunda simulação foi desenvolvida para demonstrar a importância da limitação de tentativas de autenticação.

Resultados:

- Duas tentativas rejeitadas.
- Bloqueio após atingir o limite estabelecido.

O exercício demonstrou como mecanismos de proteção podem interromper tentativas repetidas de autenticação.

Arquivos relacionados:

- "Simulação web" (scripts/simulacao_web.py)
- "Simulação de proteção" (scripts/protecao_web.py)
- "Resultados da simulação" (resultados/simulacao-web.txt)
- "Resultados da proteção" (resultados/protecao-web.txt)

🗂️ Cenário 3 — SMB e Password Spraying

A enumeração SMB permitiu identificar a utilização do protocolo SMBv1, considerado obsoleto e inadequado para ambientes corporativos modernos.

Posteriormente, foi desenvolvida uma simulação local em Python representando três contas corporativas fictícias.

Resultados

Indicador| Quantidade
Contas analisadas| 3
Autenticações rejeitadas| 2
Autenticações bem-sucedidas| 1

A simulação demonstrou os riscos associados à utilização de senhas previsíveis em ambientes corporativos.

Arquivos relacionados:

- "Resultado da enumeração SMB" (resultados/smb.txt)
- "Simulação Password Spraying" (scripts/simulacao_smb.py)
- "Resultados da simulação" (resultados/simulacao-smb.txt)

🛡️ Recomendações de segurança

- Utilizar senhas fortes e exclusivas.
- Implementar autenticação multifator quando suportada.
- Limitar tentativas de autenticação.
- Monitorar registros de acesso.
- Desativar protocolos obsoletos.
- Substituir FTP por alternativas seguras, como SFTP.
- Restringir o acesso aos serviços internos.
- Aplicar o princípio do privilégio mínimo.
- Manter sistemas e aplicações atualizados.

As recomendações detalhadas estão disponíveis em "documentacao/mitigacoes.md" (documentacao/mitigacoes.md).

📁 Organização do projeto

- "documentacao/" — Recomendações de segurança.
- "resultados/" — Registros dos testes e simulações.
- "scripts/" — Códigos Python utilizados nas simulações.
- "wordlists/" — Listas fictícias de usuários e senhas.
- "README.md" — Documentação principal.

📚 Aprendizados adquiridos

Durante o desenvolvimento do projeto, foram exercitados conhecimentos relacionados à configuração de redes virtuais, utilização do terminal Linux, identificação de serviços, criação de wordlists, programação em Python e documentação técnica.

O projeto também permitiu compreender a importância dos mecanismos de autenticação, do monitoramento de eventos e da implementação de medidas preventivas.

✅ Conclusão

O laboratório contribuiu para o desenvolvimento de conhecimentos práticos em CyberSecurity, permitindo relacionar conceitos de segurança da informação com situações que podem ocorrer em ambientes corporativos.

As atividades demonstraram a importância de identificar configurações inseguras e implementar mecanismos adequados de proteção.

⚠️ Aviso ético

Este projeto possui finalidade exclusivamente acadêmica e educacional.

Os exercícios foram desenvolvidos em ambiente virtualizado e controlado. As simulações Python de autenticação Web e Password Spraying foram realizadas localmente, sem automatizar tentativas contra serviços reais.

📖 Referências

- "Kali Linux — Medusa" (https://www.kali.org/tools/medusa/)
- "Nmap" (https://nmap.org/)
- "DVWA" (https://github.com/digininja/DVWA)
- "OWASP — Authentication Cheat Sheet" (https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- "MITRE ATT&CK — Password Spraying" (https://attack.mitre.org/techniques/T1110/003/)

👨‍💻 Autor

Bruno Musser

Estudante de Engenharia da Computação.

"Perfil no GitHub" (https://github.com/Bruno-mu21)
