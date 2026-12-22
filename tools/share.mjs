// site/share.png, the picture that goes with a shared link: the top of the page itself.
// Needs ../song-to-atari for its Chrome helper.
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { chrome } from '../../song-to-atari/tools/chrome.mjs';

const c = await chrome(pathToFileURL(path.resolve('site/index.html')).href, { width: 1200, height: 630 });
try {
  await c.js(`document.head.append(Object.assign(document.createElement('style'), { textContent: '.bar,.dial,main,.crawl{display:none!important}.hero{min-height:630px;display:grid;align-items:center;padding:0!important}.hero-grid{zoom:.95}.lede{font-size:25px!important}::-webkit-scrollbar{display:none}' }));
    document.querySelector('.lede').textContent = 'A song for every RetroVerse game, day and night.'`);
  await c.wait(6000); await c.js(`document.getElementById('ident-now').textContent = 'ALWAYS ON'`); await c.shot('site/share.png'); console.log('Made site/share.png');
} finally { await c.close(); }
