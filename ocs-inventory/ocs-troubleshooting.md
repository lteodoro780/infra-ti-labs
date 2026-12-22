# OCS Inventory — HTTP 500 no envio de inventário

**Sintoma** — o agente envia o inventário, mas a requisição recebe HTTP 500. O status sozinho não revela a causa. Use um único agente de laboratório e anote a hora do envio.

## Hipóteses e evidências

Em Debian com Apache, confira a configuração e correlacione o horário do envio com o log local. Os caminhos variam por instalação.

```bash
sudo apachectl configtest
sudo apache2ctl -M | grep -i perl
sudo tail -n 80 /var/log/apache2/error.log
```

| Evidência | Correção a avaliar |
| --- | --- |
| Erro de sintaxe ou diretiva duplicada | Reveja a configuração habilitada do OCS e restaure a última versão válida antes de recarregar o Apache. |
| Log indica módulo Perl ausente | Confira a dependência indicada e a versão exigida pelo OCS. |
| Log indica falha de conexão com o banco | Confira host, porta e base. Para acesso negado, revise as permissões da conta do serviço com o administrador. |

## Validação

Após corrigir a causa confirmada, repita o teste de configuração. Reenvie o inventário da mesma máquina e confira o horário da última atualização no console e a ausência de novo erro no log. Uma página inicial acessível, sozinha, não comprova a ingestão.

Guarde apenas resultados sanitizados. Configurações, logs e dumps podem expor dados de máquinas e credenciais.

[Referência do apachectl](https://httpd.apache.org/docs/2.4/programs/apachectl.html) · [Agente OCS](agente-ocs.md)
