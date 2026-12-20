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

## Versões em espanhol (/es/) e inglês (/en/)
- `es/index.html` e `en/index.html` são **geradas** a partir do `index.html`: não edite elas direto.
- Mudou algum texto em português? Rode `python ferramentas/gerar-es.py` e `python ferramentas/gerar-en.py`. Se algum texto da lista de tradução não for mais encontrado, o script avisa qual atualizar.
- Os textos da reserva e da mensagem do WhatsApp nos três idiomas ficam em `js/main.js` (objetos `T` e `TRADUCAO`).
- O seletor PT · ES · EN (topo e menu do celular) e os caminhos `../` ficam em `ferramentas/traducao.py`.

## Informações dos passeios (painel dos cards)
- O conteúdo do painel "Informações" de cada card fica em `ferramentas/info-passeios.py` (português, espanhol e inglês lado a lado).
- Mudou alguma informação? Edite a lista `PASSEIOS` desse arquivo e rode, nesta ordem:
  `python ferramentas/info-passeios.py`, `python ferramentas/gerar-es.py` e `python ferramentas/gerar-en.py`.
- Desktop: o painel abre ao passar o mouse. Celular: botão "Informações" no topo do card.
