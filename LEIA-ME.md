# Ana Flor Tour · site

Site estático (HTML + CSS + JS), sem build. Para testar localmente:

    python -m http.server 5173

## O que precisa ser confirmado antes de publicar

- **WhatsApp**: `js/main.js` → `CONFIG.whatsapp` (lido na lataria do bugre: 22 99993-1892).
- **Preços e detalhes dos passeios** são de exemplo:
  - nos cards: `index.html` (seção `#passeios`)
  - no cálculo da reserva: `js/main.js` → `PASSEIOS`
- **Paramotor** ainda não tem vídeo próprio: o card usa tomadas aéreas de drone.
- Ponto de embarque dos barcos (texto diz "Praia dos Anjos") e textos do FAQ.

## Vídeos

Os loops em `videos/` foram gerados dos originais (`IMG_*.MP4`) com
`ferramentas/gerar-videos.py`. **Não suba os `IMG_*.MP4` junto com o site**
(são ~830 MB). Para publicar, basta: `index.html`, `css/`, `js/`, `assets/`, `videos/`.
