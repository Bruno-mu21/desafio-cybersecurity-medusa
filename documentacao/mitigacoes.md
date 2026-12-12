🛡️ Medidas de Mitigação e Prevenção

1. Introdução

Este documento apresenta recomendações de segurança relacionadas aos serviços e mecanismos de autenticação estudados durante o laboratório de CyberSecurity.

2. Segurança FTP

Riscos

- Utilização de senhas fracas.
- Transmissão de credenciais sem criptografia no FTP convencional.
- Exposição desnecessária do serviço.
- Ausência de monitoramento de acessos.

Recomendações

- Substituir FTP por SFTP.
- Utilizar senhas fortes e exclusivas.
- Restringir conexões por meio de firewall.
- Desativar contas desnecessárias.
- Monitorar tentativas de autenticação.
- Atualizar os serviços utilizados.

3. Segurança em aplicações Web

Riscos

- Tentativas repetidas de autenticação.
- Ausência de limitação de tentativas.
- Utilização de senhas previsíveis.
- Gerenciamento inadequado de sessões.

Recomendações

- Implementar autenticação multifator.
- Aplicar limitação de tentativas de login.
- Utilizar HTTPS.
- Armazenar senhas utilizando algoritmos adequados de hash.
- Monitorar atividades suspeitas.
- Proteger cookies e identificadores de sessão.
- Implementar bloqueios temporários proporcionais ao risco.

Resultado da proteção simulada

O script de proteção desenvolvido no laboratório interrompeu a sequência de autenticação após duas falhas, demonstrando de maneira didática a importância da limitação de tentativas.

4. Segurança SMB

Vulnerabilidade identificada

Durante o escaneamento do laboratório, foi identificada a utilização do SMBv1.

Recomendações

- Desativar o SMBv1.
- Utilizar versões modernas do SMB.
- Restringir o acesso à porta 445.
- Desabilitar compartilhamentos anônimos desnecessários.
- Aplicar permissões específicas para usuários e departamentos.
- Exigir assinatura SMB quando apropriado.
- Manter os sistemas atualizados.

5. Prevenção de Password Spraying

- Utilizar senhas fortes e exclusivas.
- Bloquear senhas comuns e comprometidas.
- Implementar autenticação multifator nos sistemas compatíveis.
- Monitorar falhas de autenticação envolvendo diversas contas.
- Configurar alertas de atividades suspeitas.
- Aplicar políticas adequadas de autenticação.
- Realizar auditorias periódicas.

6. Recomendações para ambientes corporativos

Medida| Benefício
Segmentação de rede| Redução da exposição dos serviços
Firewall| Controle de conexões
Privilégio mínimo| Redução de acessos indevidos
Monitoramento de logs| Detecção de incidentes
Atualizações| Correção de vulnerabilidades
Treinamento dos funcionários| Redução de riscos humanos
Autenticação multifator| Proteção adicional das contas

7. Conclusão

A segurança de um ambiente corporativo depende da combinação de controles técnicos, políticas de autenticação, monitoramento contínuo e conscientização dos usuários.

A aplicação dessas medidas contribui para reduzir os riscos relacionados a tentativas de autenticação indevidas e configurações inseguras.
