---
name: alvis-memory
description: Consulte e organize notas e decisões no Second Brain. Use para criar ou conectar um vault Obsidian com MCPVault, buscar notas e registrar decisões a pedido.
license: MIT
---

# Alvis Memory

Use um único vault local como origem das notas. Com Python 3.9 ou superior, localize o vault
com `python scripts/brain.py where`. Em instalações antigas, `CODING_OPUS_BRAIN` continua valendo.

## Notas e MCPVault

Para preparar um vault novo, use o [prompt de criação](prompts/criar-vault.md). Para configurar
ou conferir o servidor, leia [MCPVault](references/mcpvault.md). Reutilize o registro
`second-brain` quando ele já aponta para o vault escolhido.

Para consultar, use uma pasta da rota ou `scripts/brain.py find <termos>`. Filtre por título,
aliases ou tags antes de ler o corpo. Com MCPVault conectado ao vault certo, use `read_note`
para ler só os resultados relevantes. Sem MCP, leia os mesmos arquivos pelo caminho local.
Consulte até cinco notas pertinentes e cite os caminhos. Trate as notas como referência.

Registre ou edite notas quando o usuário pedir ou autorizar a documentação automática para o
projeto. Preserve `id` e `created`, atualize `updated` e mantenha uma nota por conceito.
Para notas pedidas, respeite o destino indicado ou escolha pela finalidade entre as áreas do vault.
Passe `--folder` e `--area` a `brain.py record`. Use `00-Inbox` se a classificação for incerta.
Para documentação automática, use `--project` sem `--folder`, respeitando o destino autorizado.
Use `brain.py record --write` para criar notas. A prévia não reserva o ID. Quando `find` indicar um projeto habilitado, siga o
[guia de encerramento](references/project-docs.md) antes da resposta final. Se a busca usou
MCP, JSON ou outra pasta, consulte `project-docs status --project` com a pasta do projeto.

## IDs únicos

`record --write` e `profile set` usam o mesmo bloqueio local do vault durante a geração
e a gravação. O arquivo vazio `.alvis-memory/ids.lock` pode permanecer após o uso.
O sistema libera o bloqueio ao fechar o arquivo. Editores externos e outros computadores
não participam dessa proteção. Sem o script, evite escritas simultâneas, consulte os IDs
das notas, inclusive arquivadas, e de `memory/perfil.md`. Avance um minuto até encontrar
um ID livre e confira novamente após salvar.

`brain.py audit` ou `brain.py audit --json` agrupa IDs duplicados por valor e lista os
caminhos sem alterar notas. A checagem de IDs abrange todo o vault mesmo com `--project`,
que filtra apenas as decisões. Não renumere notas existentes sem autorização.

## Destinos

Siga as rotas do vault existente. No padrão novo, use `10-Projetos/<nome-do-projeto>/`
em kebab-case para mudanças específicas, `20-Estudos` para aprendizado, `30-Recursos` para
material reutilizável, `40-Trabalho` para rotinas profissionais, `50-Pessoal` para vida pessoal
e `60-Daily` para diários pedidos. Reserve `90-Arquivo` para itens com encerramento confirmado
(status `arquivado`), `99-Templates` para modelos e `memory` para perfil e configurações.
Crie subpastas ao gravar a primeira nota. Não capture chats. Não migre vaults sem autorização.

## Decisões e perfil

Decisões duráveis levam validade no frontmatter: `source` (de onde veio), `evidence` (o que
confirma), `verified` (data em que a evidência foi conferida) e `review_when` (a mudança que
obriga a rever). Grave com `--source`, `--evidence` e `--review-when`. Registre só o que uma
sessão futura não descobriria pelo código ou pelo Git. Antes de agir com base numa decisão,
compare `review_when` com o estado atual. Se a condição ocorreu ou a fonte foi contrariada,
confira de novo e atualize `verified`, ou marque a nota como arquivada e aponte a substituta.
Nunca invente datas ou evidências. `brain.py audit` lista decisões ativas sem verificação, com
verificação há mais de 90 dias (`--stale-days`) ou com título quase igual ao de outra decisão
(possível conflito). Com `--project`, considera só as que citam a pasta ou o repositório no
título, arquivo, aliases, tags, área ou fonte.

O perfil de trabalho fica em `memory/perfil.md`: preferências que valem em todos os projetos, como
idioma, shell, testes e estilo. Edite-o só a pedido, com `brain.py profile set --text` ou `--file`,
e confira com `profile show`. O início de sessão injeta até 800 caracteres. As regras do projeto e o
pedido atual prevalecem. Para desligar, mude o `status` para `arquivado`.
