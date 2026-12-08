# PokeDragon · Modpack

Arquivos do modpack do servidor **PokeDragon Cobblemon** (Minecraft 1.21.1 + Fabric). Não precisa baixar nada daqui: o PokeDragon Launcher instala e atualiza tudo sozinho.

## Como está organizado

- `manifest.json`: lista que o launcher lê, com o link e o hash de cada arquivo.
- `modpack-source/common/`: vai para o modpack Normal e o Lite.
- `modpack-source/normal/` e `modpack-source/lite/`: só para aquele modpack.
- `news.json` e `news/`: novidades (com imagem) que aparecem no launcher.
- Arquivos de 95 MB ou mais, como o Cobblemon, ficam anexados na Release do modpack.

## Atualizar

```bash
node scripts/generate-manifest.mjs --version 1.0.1 --release modpack-1.0.0
```

Depois envie `manifest.json` e as pastas alteradas. Os jogadores recebem a atualização na próxima vez que clicarem em Jogar.
