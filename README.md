# Infra TI Labs

Laboratórios e procedimentos de suporte em Linux, Windows Server, redes, monitoramento e gestão de serviços de TI.

## Três incidentes para investigar

- [GLPI e LDAP 52e](glpi/ldap-troubleshooting.md) — diferencie a conta de serviço do usuário que tenta entrar.
- [OCS Inventory e HTTP 500](ocs-inventory/ocs-troubleshooting.md) — acompanhe o envio do agente até o registro no console.
- [Docker e acesso ao socket](linux/docker-permission-denied.md) — confira o destino e as permissões antes de alterar grupos.

## Verificações automáticas

O [GitHub Actions](.github/workflows/markdown-check.yml) valida caminhos locais de links e imagens Markdown, analisa Bash com ShellCheck e verifica PowerShell com PSScriptAnalyzer. A análise é estática. Links externos e âncoras estão fora do teste.

Para reproduzir a verificação de links em um ambiente virtual, na raiz do projeto, execute os comandos abaixo.

```sh
python -m pip install markdown-it-py==4.4.0
python -m unittest discover -s tests -v
python tests/check_links.py
```

## Conteúdo por área

| Pasta | Conteúdo |
|---|---|
| `linux/` | SSH, Docker, Debian Server |
| `windows-server/` | Active Directory, GPO, PowerShell |
| `redes/` | Diagnóstico, traceroute, descoberta de hosts |
| `glpi/` | Integração LDAP, API, gestão de chamados |
| `zabbix/` | API, host.get, grupos de hosts, triggers |
| `ocs-inventory/` | Apache, banco de dados, troubleshooting |
| `ia-local/` | Sentinela, Ollama, Open WebUI e RAG |
| `embarcados/` | Build de imagem Yocto para RK322x |
| `virtualizacao/xcp-ng/` | Virtualização offline com XCP-ng |
| `automacao/` | Scripts de automação de infraestrutura |

## Sobre os dados

Todo o conteúdo é sanitizado antes da publicação — nenhum IP real, senha, token, nome interno de servidor, log bruto ou print com dados institucionais é incluído.

Exemplos usam sempre placeholders fictícios (IPs na faixa reservada para documentação, RFC 5737, ou em redes privadas):
server01.local
glpi.example.local
zabbix.example.local
192.0.2.10

## Documentação adicional

- [Guia de sanitização](docs/guia-sanitizacao.md) — como revisar um material antes de publicar
- [CHANGELOG](CHANGELOG.md) — histórico de mudanças no repositório
- [SECURITY](SECURITY.md) — política de divulgação de vulnerabilidades

## Licença

MIT — veja [LICENSE](LICENSE).

