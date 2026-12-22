# Docker — acesso negado ao socket

**Sintoma de laboratório** — `permission denied while trying to connect to the Docker daemon socket`. Identifique o destino do cliente antes de alterar permissões.

```bash
docker context show
docker context inspect --format '{{.Endpoints.docker.Host}}'
id -nG
```

## Hipóteses e correção

- **Destino diferente do esperado.** Confira o contexto e a variável `DOCKER_HOST`. Em modo rootless, o socket pertence à sessão do usuário e pode ficar fora de `/var/run`.
- **Serviço local indisponível.** Para o Docker do sistema em Linux com systemd, consulte `systemctl status docker` e o log do serviço. Trate a falha identificada antes de mexer nos grupos.
- **Socket local sem acesso.** Se o destino for `/var/run/docker.sock`, compare `ls -l /var/run/docker.sock` com os grupos da sessão. Se o acesso já foi autorizado e concedido, abra uma nova sessão para atualizar os grupos.

## Validação

Na conta e no contexto originais, execute `docker version` e confira se aparecem os dados do servidor esperado. Registre o resultado sem expor o endereço do ambiente.

O grupo `docker` pode conceder privilégios equivalentes aos de root. Evite liberar o socket para todos. Avalie o [modo rootless](https://docs.docker.com/engine/security/rootless/) e as [orientações do Docker](https://docs.docker.com/engine/install/linux-postinstall/).
