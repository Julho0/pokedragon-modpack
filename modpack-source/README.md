# Arquivos do modpack

Tudo aqui vai para a pasta `.pokedragon` dos jogadores, na mesma estrutura da `.minecraft`. Existem dois modpacks, que o jogador escolhe no launcher:

```text
modpack-source/
├── common/   vai para o Normal e o Lite (Cobblemon, Fabric API, servers.dat...)
├── normal/   só no Normal (mods visuais, shaders, configs mais bonitas)
└── lite/     só no Lite (configs mais leves)
```

Dentro de cada pasta use `mods/`, `config/`, `shaderpacks/` etc. Um arquivo em `normal/` ou `lite/` com o mesmo caminho de um em `common/` substitui o de `common/` naquele modpack. Por exemplo, `lite/config/sodium-options.json` vale só no Lite e o Normal continua com o de `common/`.

## Mods básicos

Baixe a versão **Fabric 1.21.1** de cada um e coloque em `common/mods/`:

| Mod | Para quê | Também no servidor |
| --- | --- | --- |
| [Cobblemon](https://modrinth.com/mod/cobblemon) | O mod | Sim |
| [Fabric API](https://modrinth.com/mod/fabric-api) | Obrigatório | Sim |
| [Fabric Language Kotlin](https://modrinth.com/mod/fabric-language-kotlin) | Obrigatório para o Cobblemon | Sim |
| [Sodium](https://modrinth.com/mod/sodium) | FPS | Não |
| [Lithium](https://modrinth.com/mod/lithium) | Desempenho | Sim |
| [FerriteCore](https://modrinth.com/mod/ferrite-core) | Menos RAM | Sim |
| [Entity Culling](https://modrinth.com/mod/entityculling) | FPS | Não |
| [Iris](https://modrinth.com/mod/iris) | Shaders | Não |
| [Mod Menu](https://modrinth.com/mod/modmenu) | Menu de mods | Não |
| [JourneyMap](https://modrinth.com/mod/journeymap) | Mapa | Opcional |
| [AppleSkin](https://modrinth.com/mod/appleskin) | Fome e saturação | Opcional |
| [Simple Voice Chat](https://modrinth.com/plugin/simple-voice-chat) | Voz por proximidade | Sim |
| [3D Skin Layers](https://modrinth.com/mod/3dskinlayers) | Skins em 3D | Não |
| [Chat Heads](https://modrinth.com/mod/chat-heads) | Cabeça no chat | Não |

Os links são só para baixar. O launcher sempre busca os arquivos no seu GitHub.

## Publicar

Veja o README na raiz deste repositório.
