# Commit Identity Audit

Uma ferramenta de linha de comando, local e sem dependências externas, para
verificar se os commits recentes usam um endereço de autoria no formato
`noreply` do GitHub ou outro endereço que talvez precise ser associado à conta.

A ferramenta nunca exibe os endereços de e-mail encontrados e não faz chamadas
de rede. Ela não consegue verificar se um endereço alternativo está confirmado
na sua conta GitHub; para isso, confira **Settings → Emails**.

## Instalação

Requer Python 3.10 ou mais recente e Git.

```bash
python -m pip install .
```

## Uso

Execute dentro de um repositório ou informe o caminho:

```bash
commit-identity-audit
commit-identity-audit C:/src/meu-projeto --limit 50
commit-identity-audit . --json
```

Por padrão, o relatório mostra os 20 commits mais recentes. `--limit` aceita
valores de 1 a 200. A saída JSON também oculta os endereços: inclui hash, nome
de autoria, data, assunto do commit e apenas uma categoria do endereço.

## Como ler o relatório

- **GitHub noreply format**: o endereço tem o formato `users.noreply.github.com`.
  Confira se o commit aparece atribuído à conta esperada.
- **Other address**: o endereço não usa esse formato. O GitHub ainda pode associá-lo
  à sua conta se ele estiver adicionado e verificado nas configurações de e-mail.
- **No commits found**: não há commits no histórico lido ou o Git não conseguiu
  acessar o repositório.

Este utilitário é um diagnóstico local. Ele não altera o histórico ou a
configuração do Git, não envia dados e não determina a elegibilidade em programas
de terceiros.

## Privacidade

Os endereços dos commits são lidos localmente apenas para classificação. Eles não
aparecem no terminal nem no JSON. Não há telemetria, acesso à rede ou gravação no
repositório analisado.

## Licença

MIT. Consulte [LICENSE](LICENSE).

## Nota do projeto

Esta versão inicial foi preparada com auxílio de IA. Revise o código e os
relatórios antes de confiar neles; as regras de atribuição do GitHub e os
critérios de programas externos são determinados por esses serviços, não por
esta ferramenta.
