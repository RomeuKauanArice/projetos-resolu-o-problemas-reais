# Supply Chain Pipeline - Automação de Processos com Cron em Ambiente Dockerizado

---

## 1. Título do Projeto

**Supply Chain Pipeline: Automação de Processos com Cron em Ambiente Dockerizado**

---

## 2. Objetivo do Projeto

Este projeto tem como objetivo automatizar a execução periódica de um pipeline de processamento relacionado à cadeia de suprimentos, utilizando scripts shell agendados via cron dentro de um container Docker. A automação visa garantir a execução confiável e contínua do pipeline, com monitoramento por meio de logs para facilitar o acompanhamento e o diagnóstico.

---

## 3. Arquitetura do Projeto

- **Docker Container:** Ambiente isolado baseado na imagem `python:3.11-slim`, configurado para rodar o serviço cron e executar scripts shell.
- **Cron:** Serviço de agendamento de tarefas que executa o script `run_pipeline.sh` a cada minuto.
- **Script `run_pipeline.sh`:** Script principal responsável por executar as tarefas do pipeline.
- **Logs:** Saída e erros do script são redirecionados para `/var/log/cron_pipeline.log` para monitoramento.
- **Entrypoint (`entrypoint.sh`):** Script que inicializa o serviço cron e mantém o container ativo exibindo logs em tempo real.

---

## 4. Detalhamento dos Componentes

| Componente           | Descrição                                                                                  |
|---------------------|--------------------------------------------------------------------------------------------|
| Dockerfile          | Define a imagem base, instala dependências (cron, bash, procps), copia scripts e configura o ambiente. |
| `entrypoint.sh`     | Script de inicialização que inicia o cron e mantém o container ativo com logs em tempo real. |
| `/etc/cron.d/supplychain-cron` | Arquivo de configuração do cron que agenda a execução do script a cada minuto.           |
| `run_pipeline.sh`   | Script shell que contém a lógica do pipeline a ser executada periodicamente.               |
| `/var/log/cron_pipeline.log` | Arquivo onde são armazenados os logs de execução do script para monitoramento.           |

---

## 5. Dificuldades Encontradas

- **Ausência de ferramentas básicas na imagem slim:** Comandos como `ps` não estavam disponíveis, dificultando o diagnóstico inicial.
- **Localização do script:** O script `run_pipeline.sh` foi copiado para um subdiretório (`/app/infra/app/`), o que exigiu ajustes no caminho usado pelo cron.
- **Confusão entre crontab do usuário e arquivos em `/etc/cron.d/`:** O comando `crontab -l` não lista arquivos em `/etc/cron.d/`, gerando dúvidas sobre se o cron estava lendo a configuração.
- **Monitoramento dos logs:** Inicialmente, o arquivo de log estava vazio, exigindo testes manuais para garantir que o script estava sendo executado corretamente.
- **Manter o container ativo:** Necessidade de ajustar o `entrypoint.sh` para iniciar o cron em foreground e manter o container rodando exibindo logs.

---

## 6. Debug e Diagnóstico

- Uso do comando `pgrep cron` para confirmar que o serviço cron estava rodando.
- Busca recursiva (`find / -name run_pipeline.sh`) para localizar o script dentro do container.
- Verificação das permissões do script para garantir que ele pudesse ser executado.
- Execução manual do script para validar sua funcionalidade e saída.
- Monitoramento do arquivo de log `/var/log/cron_pipeline.log` para acompanhar a execução e identificar erros.
- Ajustes no `entrypoint.sh` para iniciar o cron corretamente e manter o container ativo.

---

## 7. Retrabalho Realizado

- Ajuste do caminho do script no arquivo de configuração do cron para refletir a localização real do script.
- Inclusão do pacote `procps` para disponibilizar ferramentas básicas de diagnóstico como `ps`.
- Modificação do `entrypoint.sh` para iniciar o cron em foreground (`cron -f &`) e usar `tail -F` para exibir logs e manter o container ativo.
- Revisão das permissões dos arquivos para garantir execução correta.
- Testes manuais para validar o funcionamento do pipeline e do cron.

---

## 8. Resultados Obtidos

- Pipeline automatizado executando periodicamente dentro do container Docker.
- Serviço cron rodando corretamente e executando o script conforme agendado.
- Logs centralizados em `/var/log/cron_pipeline.log` para fácil monitoramento.
- Container configurado para permanecer ativo exibindo logs em tempo real, facilitando o acompanhamento.
- Diagnóstico e resolução de problemas comuns em ambientes Docker com cron.

---

## 9. Pontos para Melhorias no Longo Prazo

- **Rotação de logs:** Implementar rotação automática dos logs para evitar crescimento excessivo do arquivo.
- **Monitoramento avançado:** Integrar ferramentas de monitoramento e alertas para falhas na execução do pipeline.
- **Testes automatizados:** Criar testes automatizados para validar o funcionamento do script e do cron.
- **Documentação:** Expandir o README com exemplos de uso, troubleshooting e contribuições.
- **Segurança:** Revisar permissões e usuários para rodar o cron e scripts com menor privilégio possível.
- **Escalabilidade:** Avaliar a execução do pipeline em múltiplos containers ou orquestração via Kubernetes para maior robustez.
- **Melhoria do script:** Otimizar o `run_pipeline.sh` para melhor tratamento de erros e logs mais detalhados.

---

## 10. Como Rodar o Projeto

1. Clone o repositório:

```bash
git clone <url-do-repositorio>
cd <nome-do-projeto>
