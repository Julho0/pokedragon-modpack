#!/usr/bin/env node
// Gera o manifest.json a partir de modpack-source/{common,normal,ultra,lite}/ (mods, configs, shaders...).
// Tudo é servido pelo GitHub: arquivos pequenos pelo raw do repositório e os grandes
// (>= 95 MB, limite do git no GitHub) por uma Release, com --release <tag>.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const REPO = 'Julho0/pokedragon-modpack';

function parseArgs(argv) {
  const args = {
    sourceDir: 'modpack-source',
    outFile: 'manifest.json',
    baseUrl: `https://raw.githubusercontent.com/${REPO}/main/modpack-source`,
    largeUrl: '',
    release: '',
    minecraft: '1.21.1',
    largeMb: 0,
    version: '1.0.0',
    loaderVersion: '',
    serverHost: 'pokedragon.minesrv.net',
    serverPort: 25577, // porta real: o app mobile não consulta o SRV do domínio
    ramMb: 6144
  };

  for (let i = 0; i < argv.length; i += 1) {
    const key = argv[i];
    const next = argv[i + 1];
    if (!next) continue;
    if (key === '--source') args.sourceDir = next;
    if (key === '--out') args.outFile = next;
    if (key === '--base-url') args.baseUrl = next.replace(/\/+$/, '');
    if (key === '--large-url') args.largeUrl = next.replace(/\/+$/, '');
    if (key === '--large-mb') args.largeMb = Number(next) || 0;
    if (key === '--version') args.version = next;
    if (key === '--loader') args.loaderVersion = next;
    if (key === '--minecraft') args.minecraft = next;
    if (key === '--release') args.release = next;
    if (key === '--server') args.serverHost = next;
    if (key === '--port') args.serverPort = Number(next) || 25565;
    if (key === '--ram') args.ramMb = Number(next) || 6144;
  }

  if (args.release && !args.largeUrl) {
    args.largeUrl = `https://github.com/${REPO}/releases/download/${args.release}`;
  }
  if (!args.largeMb) {
    args.largeMb = /github/i.test(args.baseUrl) ? 95 : 280;
  }
  return args;
}

function sha256File(filePath) {
  const data = fs.readFileSync(filePath);
  return { sha256: crypto.createHash('sha256').update(data).digest('hex'), size: data.length };
}

function inferCategory(relPath) {
  const normalized = relPath.replace(/\\/g, '/').toLowerCase();
  if (normalized.startsWith('mods/')) return 'mod';
  if (normalized.startsWith('config/') || normalized.startsWith('defaultconfigs/')) return 'config';
  if (normalized.startsWith('resourcepacks/')) return 'resourcepack';
  if (normalized.startsWith('shaderpacks/')) return 'shaderpack';
  return 'other';
}

function prettify(filePath) {
  return path.basename(filePath, path.extname(filePath)).replace(/[-_]+/g, ' ');
}

const SKIP = new Set(['readme.md', 'servers.dat_old', '.gitkeep']);

function walkFiles(dir, rootDir, collected = []) {
  if (!fs.existsSync(dir)) return collected;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walkFiles(full, rootDir, collected);
    } else if (entry.isFile() && !SKIP.has(entry.name.toLowerCase())) {
      collected.push({ full, rel: path.relative(rootDir, full).replace(/\\/g, '/') });
    }
  }
  return collected;
}

async function latestFabricLoader(mc) {
  const res = await fetch(`https://meta.fabricmc.net/v2/versions/loader/${mc}`);
  if (!res.ok) throw new Error(`Fabric Meta respondeu HTTP ${res.status}`);
  const list = await res.json();
  const stable = list.find((v) => v.loader.stable) ?? list[0];
  if (!stable) throw new Error(`Nenhum Fabric Loader encontrado para ${mc}`);
  return stable.loader.version;
}

const args = parseArgs(process.argv.slice(2));
const rootDir = path.resolve(process.cwd(), args.sourceDir);
// Imagens do menu do jogo (FancyMenu)
execFileSync(process.platform === 'win32' ? 'python' : 'python3', [path.join(path.dirname(fileURLToPath(import.meta.url)), 'menu_assets.py'), args.version, args.minecraft], { stdio: 'inherit' });

const loaderVersion = args.loaderVersion || (await latestFabricLoader(args.minecraft));
console.log(`Minecraft ${args.minecraft} · Fabric Loader ${loaderVersion}`);

const largeThresholdBytes = args.largeMb * 1024 * 1024;
const largeFiles = [];

// common/ vai para todos os perfis; o Ultra é o Normal mais o que está em ultra/.
// Um arquivo com o mesmo caminho numa camada de baixo desta lista substitui o das de cima naquele perfil.
const PROFILES = ['normal', 'lite', 'ultra'];
const layers = [
  { dir: 'common', profiles: PROFILES },
  { dir: 'normal', profiles: ['normal', 'ultra'] },
  { dir: 'lite', profiles: ['lite'] },
  { dir: 'ultra', profiles: ['ultra'] }
].map((layer) => ({
  ...layer,
  // Arquivos em <camada>/once/ são configurações do jogador: o launcher só aplica na primeira vez ou ao trocar de modpack
  files: walkFiles(path.join(rootDir, layer.dir), path.join(rootDir, layer.dir)).map((f) =>
    f.rel.startsWith('once/') ? { ...f, src: f.rel, rel: f.rel.slice(5), once: true } : { ...f, src: f.rel }
  )
}));

const winner = new Map(); // "perfil:rel" -> camada que vale naquele perfil
for (const layer of layers) {
  for (const { rel } of layer.files) for (const p of layer.profiles) winner.set(`${p}:${rel}`, layer);
}

const files = [];
for (const layer of layers) {
  for (const { full, rel, src, once } of layer.files) {
    const profiles = layer.profiles.filter((p) => winner.get(`${p}:${rel}`) === layer);
    if (profiles.length === 0) continue;

    const { sha256, size } = sha256File(full);
    const encodedRel = `${layer.dir}/${src}`.split('/').map(encodeURIComponent).join('/');
    let fileUrl = `${args.baseUrl}/${encodedRel}`;
    // O Cobblemon vai sempre na Release: o .gitignore deixa ele fora do git, mesmo o do Lite, que é menor
    if (args.largeUrl && (size >= largeThresholdBytes || path.basename(rel).startsWith('Cobblemon-fabric-'))) {
      // assets da Release ficam todos na raiz da tag: fora de common/ o nome leva a camada na frente, para a versão do Lite não colidir
      // GitHub Releases troca espaços por ponto no nome do asset
      const baseName = (layer.dir === 'common' ? '' : `${layer.dir}-`) + path.basename(rel);
      const assetName = /github\.com/i.test(args.largeUrl)
        ? encodeURIComponent(baseName.replace(/ /g, '.'))
        : encodeURIComponent(baseName);
      fileUrl = `${args.largeUrl}/${assetName}`;
      if (!largeFiles.some((lf) => lf.url === fileUrl)) {
        largeFiles.push({ rel: `${layer.dir}/${rel}`, sizeMb: (size / 1048576).toFixed(2), url: fileUrl });
      }
    }
    files.push({
      path: rel,
      url: fileUrl,
      sha256,
      size,
      required: true,
      category: inferCategory(rel),
      name: prettify(rel),
      ...(profiles.length < PROFILES.length ? { profiles } : {}),
      ...(once ? { once: true } : {})
    });
  }
}

// Arquivos que a licença só deixa baixar do Modrinth (ex.: Complementary): entram no manifest com a URL do CDN, sem cópia no repositório
const externosPath = path.join(rootDir, 'externos.json');
if (fs.existsSync(externosPath)) {
  for (const e of JSON.parse(fs.readFileSync(externosPath, 'utf8'))) {
    files.push({ path: e.path, url: e.url, sha256: e.sha256, size: e.size, required: true, category: inferCategory(e.path), name: prettify(e.path), ...(e.profiles ? { profiles: e.profiles } : {}) });
  }
}

const modCount = (p) => files.filter((f) => f.category === 'mod' && (!f.profiles || f.profiles.includes(p))).length;
const manifest = {
  modpackName: 'PokeDragon Cobblemon',
  modpackVersion: args.version,
  minecraftVersion: args.minecraft,
  loader: 'fabric',
  loaderVersion,
  recommendedRamMb: args.ramMb,
  serverHost: args.serverHost,
  serverPort: args.serverPort,
  discordUrl: 'https://discord.gg/PrynbHZVu3',
  websiteUrl: 'https://loja.pokedragon.workers.dev/',
  managedDirs: ['mods', 'config', 'resourcepacks', 'shaderpacks'],
  files,
  news: [
    // Novidades escritas à mão em news.json (as mais novas primeiro); imagens em news/ viram links do GitHub
    ...(fs.existsSync('news.json') ? JSON.parse(fs.readFileSync('news.json', 'utf8')) : []).map((n) => ({
      ...n,
      ...(n.image && !/^https?:/.test(n.image)
        ? { image: `https://raw.githubusercontent.com/${REPO}/main/${n.image.split('/').map(encodeURIComponent).join('/')}` }
        : {})
    })),
    {
      id: `v${args.version}`,
      title: `Modpack v${args.version}`,
      date: new Date().toISOString().slice(0, 10),
      tag: 'Atualização',
      summary: `Cobblemon em Minecraft ${args.minecraft} com Fabric ${loaderVersion} · Normal com ${modCount('normal')} mods, Ultra com ${modCount('ultra')}, Mobile com ${modCount('lite')}.`
    }
  ]
};

const outPath = path.resolve(process.cwd(), args.outFile);
fs.writeFileSync(outPath, JSON.stringify(manifest, null, 2), 'utf8');
console.log(`\nManifesto gerado em ${outPath} com ${files.length} arquivo(s).`);

if (largeFiles.length > 0) {
  console.log(`\nArquivos grandes servidos pela Release (>= ${args.largeMb} MB):`);
  for (const lf of largeFiles) console.log(`  - ${lf.rel} (${lf.sizeMb} MB) -> ${lf.url}`);
  if (args.release) {
    const list = largeFiles.map((lf) => `"${path.join(args.sourceDir, lf.rel)}"`).join(' ');
    console.log(`\nSuba esses arquivos na Release com o GitHub CLI:\n  gh release create ${args.release} --title "Modpack ${args.version}" --notes ""\n  gh release upload ${args.release} ${list} --clobber`);
  } else {
    console.log('\nAtenção: passe --release <tag> para que esses arquivos tenham URL válida.');
  }
}
