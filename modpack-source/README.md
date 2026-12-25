# Arquivos do modpack

Tudo aqui vai para a pasta `.pokedragon` dos jogadores, na mesma estrutura da `.minecraft`. Existem três modpacks, que o jogador escolhe no launcher:

```text
modpack-source/
├── common/   vai para todos (Cobblemon, Fabric API, servers.dat...)
├── normal/   vai para o Normal e o Ultra (mods visuais, shaders, configs mais bonitas)
├── lite/     só no Lite (configs mais leves)
└── ultra/    só no Ultra, o mais pesado (configs; os mods, shaders e texturas dele estão em externos.json, baixados do Modrinth)
```

Dentro de cada pasta use `mods/`, `config/`, `shaderpacks/` etc. Um arquivo em `normal/` ou `lite/` com o mesmo caminho de um em `common/` substitui o de `common/` naquele modpack. Por exemplo, `lite/config/sodium-options.json` vale só no Lite e o Normal continua com o de `common/`.

Arquivos dentro de `normal/once/` ou `lite/once/` são configurações do jogador (`options.txt`, `config/sodium-options.json`). O launcher só aplica na primeira vez ou quando o jogador troca de modpack; no `options.txt` ele troca só as chaves listadas, mantendo teclas, volume e skin do jogador.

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
| [ModernFix](https://modrinth.com/mod/modernfix) | Abre mais rápido, menos RAM | Sim |
| [ImmediatelyFast](https://modrinth.com/mod/immediatelyfast) | FPS em interfaces e entidades | Não |
| [Dynamic FPS](https://modrinth.com/mod/dynamic-fps) | Reduz FPS com o jogo minimizado | Não |
| [CustomSkinLoader](https://modrinth.com/mod/customskinloader) | Skin da conta original no modo offline | Não |
| [Sodium Extra](https://modrinth.com/mod/sodium-extra) | Mais opções de desempenho no menu do Sodium | Não |
| [Simple Discord RPC](https://modrinth.com/mod/simple-discord-rpc) + [CraterLib](https://modrinth.com/mod/craterlib) | "Jogando PokeDragon" no Discord, com jogadores online (`config/simple-rpc`) | Não |
| [More Culling](https://modrinth.com/mod/moreculling) + [Cloth Config](https://modrinth.com/mod/cloth-config) | Deixa de desenhar blocos escondidos | Não |
| [BadOptimizations](https://modrinth.com/mod/badoptimizations) | Pequenas otimizações de render | Não |
| [Krypton](https://modrinth.com/mod/krypton) | Rede mais leve | Sim |
| [FancyMenu](https://modrinth.com/mod/fancymenu) + [Konkrete](https://modrinth.com/mod/konkrete) + [Melody](https://modrinth.com/mod/melody) | Menus personalizados | Não |

O Sodium está na 0.8.13 porque o Sodium Extra exige exatamente essa versão.

Os links são só para baixar. O launcher sempre busca os arquivos no seu GitHub.

## Publicar

Veja o README na raiz deste repositório.
