# GLPI e Active Directory — erro LDAP 52e

**Sintoma registrado** — o GLPI retornou `AcceptSecurityContext error, data 52e`. O código sugere credenciais inválidas. A mensagem isolada não identifica qual conta falhou. O roteiro abaixo separa as hipóteses para um laboratório.

## Em qual etapa ocorre a falha?

| Evidência | Hipótese | Próxima verificação |
| --- | --- | --- |
| A conexão nem chega à autenticação | DNS, conectividade ou certificado | Confirme o nome do servidor, a porta configurada e a cadeia de confiança TLS. |
| O teste de conexão do diretório retorna 52e | Credencial da conta de serviço | Confira o identificador configurado e o estado da conta com o responsável pelo AD. |
| A conexão passa, mas a busca não localiza o usuário | Escopo ou filtro incorreto | Confira Base DN, unidade organizacional, filtro e campo de login com uma conta de teste. |
| A busca encontra a conta e só o login falha | Conta do usuário ou diretório selecionado | Confira no log o horário e a etapa. Se a autenticação passou, revise a entidade e o perfil no GLPI. |

## Correção e aceite

1. Registre o estado anterior sem copiar senhas. Corrija apenas o campo cuja divergência foi confirmada. Evite tentativas repetidas que possam bloquear a conta.
2. Repita o teste de conexão e a busca. Faça login em uma nova sessão com a conta de laboratório e confira se ela vê apenas a entidade e as funções esperadas.
3. Se o problema persistir, restaure a configuração válida anterior. Documente etapa, horário, resultado e código sanitizado, sem dados do domínio.

[Diretórios LDAP no GLPI](https://help.glpi-project.org/documentation/modules/configuration/authentication/ldap) · [Verificações no servidor](../windows-server/ldap-glpi-troubleshooting.md)
