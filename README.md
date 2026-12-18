# Alvis Memory

Skill independente para consultar e organizar notas e decisões em um vault Obsidian usado
como Second Brain. O [MCPVault](https://github.com/bitbonsai/mcpvault) fornece acesso às notas.

## Primeiros passos

1. Adicione a pasta [skills/alvis-memory](skills/alvis-memory) à pasta de skills do cliente.
2. Para um vault novo, use o [prompt de criação](skills/alvis-memory/prompts/criar-vault.md).
   Se já usa Coding Opus, selecione a mesma pasta Second Brain.
3. Conecte o servidor com o [guia do MCPVault](skills/alvis-memory/references/mcpvault.md).

## Documentação automática por projeto

Habilite a documentação por projeto ou como padrão pessoal para registrar alterações
importantes ao concluir uma tarefa.
A consulta ao Second Brain orienta o agente a registrar uma nota curta com a mudança, o motivo
e as verificações. Veja [como ativar e definir o destino](skills/alvis-memory/references/project-docs.md).

Os scripts Python foram adaptados do Coding Opus e preservam o formato da memória local.
Consulte o [guia do arquivo de conversas](skills/alvis-memory/references/conversas.md) para abrir
registros de instalações anteriores.
Créditos e avisos MIT estão em [LICENSE](LICENSE) e [licenses/obsidian-LICENSE](licenses/obsidian-LICENSE).
