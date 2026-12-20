"""Gera en/index.html (versão em inglês) a partir de index.html.

Uso:  python ferramentas/gerar-en.py
Rode de novo sempre que mudar algum texto no index.html em português.
Se um texto da lista abaixo não for encontrado, o script para e mostra qual foi:
aí é só atualizar o par (português, inglês) correspondente.
Os textos do JavaScript (reserva, mensagem do WhatsApp) ficam em js/main.js, no objeto T.
Painéis "Informações": ferramentas/info-passeios.py. Seletor de idioma e caminhos: ferramentas/traducao.py.
"""
import os, importlib.util

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (português, inglês) — trocados em todas as ocorrências, nesta ordem
PARES = [
    # ---------- cabeçalho do documento ----------
    ('<html lang="pt-BR">', '<html lang="en">'),
    ('<title>Ana Flor Tour · Arraial do Cabo por terra, mar e ar</title>',
     '<title>Ana Flor Tour · Arraial do Cabo by land, sea and air</title>'),
    ('content="Passeios de barco, mergulho com cilindro, snorkel, bugre, quadriciclo e paramotor em Arraial do Cabo, RJ. Monte seu passeio e reserve pelo WhatsApp."',
     'content="Boat tours, scuba diving, snorkeling, buggy rides, ATV trails and paramotor flights in Arraial do Cabo, Rio de Janeiro, Brazil. Build your tour and book on WhatsApp."'),
    ('content="Terra, mar e ar no Caribe brasileiro."', 'content="Land, sea and air in the Brazilian Caribbean."'),

    # ---------- topo e menu ----------
    ('aria-label="Instagram da Ana Flor Tour (@anaflortour.oficial)" title="@anaflortour.oficial no Instagram"',
     'aria-label="Ana Flor Tour on Instagram (@anaflortour.oficial)" title="@anaflortour.oficial on Instagram"'),
    ('aria-label="Principal"', 'aria-label="Main"'),
    ('<a href="#elementos">Elementos</a>', '<a href="#elementos">Elements</a>'),
    ('<a href="#passeios">Passeios</a>', '<a href="#passeios">Tours</a>'),
    ('<a href="#mergulho">Mergulho</a>', '<a href="#mergulho">Diving</a>'),
    ('<a href="#reservar">Reservar</a>', '<a href="#reservar">Book</a>'),
    ('<a href="#onde">Onde estamos</a>', '<a href="#onde">Find us</a>'),
    ('aria-label="Abrir menu"', 'aria-label="Open menu"'),
    ('<span>Chamar no WhatsApp</span>', '<span>Message us on WhatsApp</span>'),

    # ---------- mensagens prontas do WhatsApp ----------
    ('data-whats="Olá! Vim pelo site e quero saber dos passeios."', 'data-whats="Hi! I found you on your website and I\'d like to know about the tours."'),
    ('data-whats="Olá! Vim pelo site e quero montar um passeio."', 'data-whats="Hi! I found you on your website and I\'d like to plan a tour."'),
    ('data-whats="Olá! Vim pelo site."', 'data-whats="Hi! I found you on your website."'),
    ('data-whats="Olá! Estou indo até a base de vocês na Rua Rebeche."', 'data-whats="Hi! I\'m on my way to your base on Rua Rebeche."'),
    ('data-whats="Olá! Tenho uma dúvida sobre os passeios."', 'data-whats="Hi! I have a question about the tours."'),

    # ---------- hero ----------
    ('22°57′S · 42°01′O', '22°57′S · 42°01′W'),
    ('<span class="linha"><span>Terra,</span></span>', '<span class="linha"><span>Land,</span></span>'),
    ('<span class="linha"><span>mar <i>&amp;</i></span></span>', '<span class="linha"><span>sea <i>&amp;</i></span></span>'),
    ('<span class="linha"><span>ar<b class="ponto">.</b></span></span>', '<span class="linha"><span>air<b class="ponto">.</b></span></span>'),
    ('Barco, mergulho, bugre, quadriciclo e paramotor no <em>Caribe brasileiro</em>.',
     'Boat, diving, buggy, ATV and paramotor in the <em>Brazilian Caribbean</em>.'),
    ('Você escolhe o elemento, a gente cuida do resto.', 'You pick the element. We take care of the rest.'),
    ('<span>Montar meu passeio</span>', '<span>Plan my tour</span>'),
    ('<span>Ver os 7 passeios</span>', '<span>See all 7 tours</span>'),
    ('aria-label="Rolar para baixo"><span>role</span>', 'aria-label="Scroll down"><span>scroll</span>'),
    ('<span>Dunas</span>', '<span>Dunes</span>'),

    # ---------- elementos ----------
    ('01 — Escolha seu elemento', '01 — Pick your element'),
    ('Três jeitos de <i>sentir</i> Arraial.', 'Three ways to <i>feel</i> Arraial.'),
    ('<span class="elemento__num mono">T</span>', '<span class="elemento__num mono">L</span>'),
    ('<span class="elemento__num mono">M</span>', '<span class="elemento__num mono">S</span>'),
    ('data-preencher>Terra</span>', 'data-preencher>Land</span>'),
    ('data-preencher>Mar</span>', 'data-preencher>Sea</span>'),
    ('data-preencher>Ar</span>', 'data-preencher>Air</span>'),
    ('<span>Bugre · Quadriciclo</span>', '<span>Buggy · ATV</span>'),
    ('Lagoas, mirantes, trilhas 4x4 e as águas rasas do Arubinha.', 'Lagoons, lookouts, 4x4 trails and the shallow waters of Arubinha.'),
    ('<span>Barco · Snorkel · Cilindro</span>', '<span>Boat · Snorkel · Scuba</span>'),
    ('Água transparente, tartarugas e a capital do mergulho no Brasil.', 'Crystal-clear water, sea turtles and the diving capital of Brazil.'),
    ('Arraial inteira lá de cima: lagoas, dunas e os dois mares.', 'All of Arraial from above: lagoons, dunes and both seas.'),

    # ---------- passeios ----------
    ('02 — Passeios', '02 — Tours'),
    ('Sete passeios, <i>um só</i> contato.', 'Seven tours, <i>one</i> contact.'),
    ('<span class="so-mouse">Passe o mouse num card para ver tudo sobre o passeio.</span><span class="so-toque">Toque em <b>Informações</b> para ver tudo sobre o passeio.</span> Em <b>Quero esse</b>, ele entra na sua reserva.',
     '<span class="so-mouse">Hover over a card to see the tour details.</span><span class="so-toque">Tap <b>Info</b> to see the tour details.</span> Select <b>Book this</b> to add the tour to your booking.'),
    ('<span>Informações</span>', '<span>Info</span>'),
    ('<span class="etiqueta">Terra</span>', '<span class="etiqueta">Land</span>'),
    ('<span class="etiqueta">Mar</span>', '<span class="etiqueta">Sea</span>'),
    ('<span class="etiqueta">Ar</span>', '<span class="etiqueta">Air</span>'),
    ('<span>Quero esse</span>', '<span>Book this</span>'),
    ('<span>/pessoa</span>', '<span>/person</span>'),
    ('<span>/bugre</span>', '<span>/buggy</span>'),
    ('<span>/quadri</span>', '<span>/ATV</span>'),
    ('<small>+ R$ 15 de embarque</small>', '<small>+ R$ 15 boarding fee</small>'),
    ('<small>2 a 4 pessoas · a partir de</small>', '<small>2–4 people · from</small>'),
    ('>R$ 149,99<', '>R$ 149.99<'),
    ('<small>até 2 pessoas</small>', '<small>up to 2 people</small>'),
    ('<h3 class="card__titulo">Passeio de barco</h3>', '<h3 class="card__titulo">Boat tour</h3>'),
    ('<li>Ilha do Farol, Gruta Azul e Pedra do Gorila</li>', '<li>Ilha do Farol, Gruta Azul and Pedra do Gorila</li>'),
    ('<li>Barco com tobogã e água mineral liberada</li>', '<li>Boat with a water slide and free mineral water</li>'),
    ('<li>Saída 11h · 4 a 5 horas</li>', '<li>Departs at 11 am · 4 to 5 hours</li>'),
    ('<h3 class="card__titulo">Mergulho com cilindro</h3>', '<h3 class="card__titulo">Scuba diving</h3>'),
    ('<li>Não precisa saber nadar</li>', '<li>No need to know how to swim</li>'),
    ('<li>Equipamento e instrutor inclusos</li>', '<li>Gear and instructor included</li>'),
    ("<li>Saída 9h · 30 min embaixo d'água</li>", '<li>Departs at 9 am · 30 min underwater</li>'),
    ('<h3 class="card__titulo">Snorkel com tartarugas</h3>', '<h3 class="card__titulo">Snorkeling with turtles</h3>'),
    ('<li>Aula e adaptação na praia, com instrutor</li>', '<li>Lesson and practice on the beach, with an instructor</li>'),
    ('<li>1h30 · Prainha ou Graçainha</li>', '<li>1 hr 30 min · Prainha or Graçainha</li>'),
    ('<small>fotos de cortesia</small>', '<small>complimentary photos</small>'),
    ('<h3 class="card__titulo">Bugre tradicional</h3>', '<h3 class="card__titulo">Classic buggy tour</h3>'),
    ('<li>Prainha, Pontal e Lagoa Vermelha</li>', '<li>Prainha, Pontal and Lagoa Vermelha</li>'),
    ('<li>Até 4 pessoas, com nosso motorista</li>', '<li>Up to 4 people, with our driver</li>'),
    ('<li>2 horas · 4 saídas por dia</li>', '<li>2 hours · 4 departures a day</li>'),
    ('<h3 class="card__titulo">Bugre Arubinha</h3>', '<h3 class="card__titulo">Arubinha buggy tour</h3>'),
    ('<li>Pórtico, Ponta da Alcaira e Monte Alto</li>', '<li>Pórtico, Ponta da Alcaira and Monte Alto</li>'),
    ('<li>4 horas · saídas 7h e 14h</li>', '<li>4 hours · departs at 7 am and 2 pm</li>'),
    ('<h3 class="card__titulo">Quadriciclo na trilha</h3>', '<h3 class="card__titulo">ATV trail ride</h3>'),
    ('<li>Lagoa Rosada, Ruína da Álcalis e trilhas 4x4</li>', '<li>Lagoa Rosada, the Álcalis ruins and 4x4 trails</li>'),
    ('<li>Guia credenciado, banheiro e chuveirão</li>', '<li>Licensed guide, restroom and shower</li>'),
    ('<li>2 horas · precisa de CNH de carro</li>', '<li>2 hours · Drivers need a valid license to drive a car</li>'),
    ('<h3 class="card__titulo">Voo de paramotor</h3>', '<h3 class="card__titulo">Paramotor flight</h3>'),
    ('<li>Voo duplo com instrutor</li>', '<li>Tandem flight with an instructor</li>'),
    ('<li>Sobre a Praia Grande ou o Pontal</li>', '<li>Over Praia Grande or Pontal</li>'),
    ('<li>Fotos e vídeo à parte</li>', '<li>Photos and videos cost extra</li>'),
    ('<small>15 min de voo</small>', '<small>15-min flight</small>'),
    ('Quer juntar <i>mais de um</i>?', 'Want to combine <i>more than one</i>?'),
    ('Combine terra, mar e ar no mesmo dia. A gente monta o roteiro.', 'Mix land, sea and air on the same day. We\'ll put the plan together.'),
    ('<span>Montar combo</span>', '<span>Build a combo</span>'),

    # ---------- imersão e profundímetro ----------
    ("03 — Debaixo d'água", '03 — Underwater'),
    ('Gelada, <i>cristalina</i><br>e cheia de vida.', 'Cold, <i>crystal-clear</i><br>and full of life.'),
    ('A ressurgência traz água fria e limpa do fundo do oceano. Resultado: visibilidade de piscina, tartarugas',
     'Upwelling brings cold, clean water up from the deep ocean. The result: pool-like visibility, sea turtles'),
    ('e cardumes a poucos metros da superfície.', 'and schools of fish just a few meters below the surface.'),
    ('<span class="medidor__rotulo mono">profundidade</span>', '<span class="medidor__rotulo mono">depth</span>'),
    ('0 m · superfície', '0 m · surface'),
    ('<h3>Saída de barco</h3>', '<h3>Boat departure</h3>'),
    ('Check-in na agência às 8h e embarque às 9h, numa embarcação de dois andares.',
     'Check-in at our office at 8 am and boarding at 9 am, on a two-deck boat.'),
    ('até 3 m · snorkel', 'up to 3 m · snorkel'),
    ('<h3>Tartarugas de perto</h3>', '<h3>Turtles up close</h3>'),
    ('Aula e adaptação na beira da praia, depois a bancada de corais da Prainha ou da Graçainha. Não precisa saber nadar, e as fotos são cortesia.',
     'Practice in shallow water with your instructor, then explore the coral reef at Prainha or Graçainha. No need to know how to swim, and the photos are on us.'),
    ('até 8 m · batismo', 'up to 8 m · discover scuba'),
    ('<h3>Primeiro mergulho com cilindro</h3>', '<h3>Your first scuba dive</h3>'),
    ("Não precisa nem saber nadar. São 30 minutos embaixo d'água, com o instrutor guiando o tour na Ilha dos Porcos ou onde a visibilidade estiver melhor no dia.",
     'You don\'t even need to know how to swim. It\'s 30 minutes underwater, with the instructor guiding you at Ilha dos Porcos or wherever visibility is best that day.'),
    ('18 m+ · credenciados', '18 m+ · certified divers'),
    ('<h3>Paredões e naufrágios</h3>', '<h3>Walls and wrecks</h3>'),
    ('Para quem já tem credencial: os pontos que fizeram de Arraial a capital do mergulho.',
     'For certified divers: the sites that made Arraial the diving capital.'),

    # ---------- terra (fim de tarde) ----------
    ('04 — Fim de tarde', '04 — Late afternoon'),
    ('O pôr do sol fica <i>mais rosa</i> de bugre.', 'Sunset looks <i>pinker</i> from a buggy.'),
    ('Saída às 16h30, som do jeito que você quiser e o céu pegando fogo no fim do dia.',
     'We leave at 4:30 pm. Choose your music and watch the sky light up at sunset.'),
    ('Prainha, Pontal, Lagoa Vermelha e Praia do Foguete em duas horas, com a gente no volante.',
     'Prainha, Pontal, Lagoa Vermelha and Praia do Foguete in two hours, with us at the wheel.'),
    ('<span>Reservar o bugre</span>', '<span>Book the buggy</span>'),

    # ---------- reserva ----------
    ('05 — Reserva em 1 minuto', '05 — Book in 1 minute'),
    ('Monte. Envie. <i>Partiu.</i>', 'Plan. Send. <i>Go!</i>'),
    ('Escolha os passeios, diga a data e quantas pessoas. A mensagem já vai pronta pro nosso WhatsApp.',
     'Choose your tours, date and group size. Review your message before sending it via WhatsApp.'),
    ('O que você quer fazer?', 'What do you want to do?'),
    ('Quando e quantos?', 'When and how many?'),
    ('<span>Data</span>', '<span>Date</span>'),
    ('<span id="rot-pessoas">Pessoas</span>', '<span id="rot-pessoas">People</span>'),
    ('aria-label="Menos uma pessoa"', 'aria-label="Remove one person"'),
    ('aria-label="Mais uma pessoa"', 'aria-label="Add one person"'),
    ('<span>Seu nome</span>', '<span>Your name</span>'),
    ('placeholder="Como podemos te chamar?"', 'placeholder="What should we call you?"'),
    ('<span>Algo mais? <small>(opcional)</small></span>', '<span>Anything else? <small>(optional)</small></span>'),
    ('placeholder="Horário preferido, crianças no grupo, hotel…"', 'placeholder="Preferred time, kids in the group, hotel…"'),
    ('<small>Estimativa</small>', '<small>Estimated total</small>'),
    ('<span>Enviar pelo WhatsApp</span>', '<span>Send via WhatsApp</span>'),
    ('Pagamento em dinheiro ou Pix (cartão: consulte o valor). A confirmação e o horário são combinados pelo WhatsApp.',
     'Pay in cash or via Pix. Ask us about pricing for card payments. We\'ll confirm your booking and departure time via WhatsApp.'),
    ('aria-label="Prévia da mensagem"', 'aria-label="Message preview"'),
    ('Oi! Monte seu passeio aí do lado que a mensagem aparece aqui 🌸', 'Hi! Plan your tour and the message shows up here 🌸'),

    # ---------- quem somos ----------
    ('06 — Quem somos', '06 — About us'),
    ('Uma flor <i>no meio</i> da areia.', 'A flower <i>in the middle</i> of the sand.'),
    ('A Ana Flor Tour nasceu em Arraial do Cabo para juntar num só lugar tudo o que a cidade tem de melhor:',
     'Ana Flor Tour was born in Arraial do Cabo to bring the best of the town together in one place:'),
    ('o mar mais transparente do Rio, dunas que parecem deserto e um céu que pede para ser visto de cima.',
     'the clearest sea in Rio, dunes that look like a desert and a sky that begs to be seen from above.'),
    ('A gente cuida de cada detalhe para você só aproveitar.', 'We take care of every detail so you can just enjoy it.'),
    ('<dd>passeios num só contato</dd>', '<dd>tours, one contact</dd>'),
    ('<dd>elementos: terra, mar e ar</dd>', '<dd>elements: land, sea and air</dd>'),
    ('<dd>saídas de bugre por dia</dd>', '<dd>buggy departures a day</dd>'),

    # ---------- onde estamos ----------
    ('07 — Onde estamos', '07 — Find us'),
    ('Passa na <i>base</i>.', 'Drop by our <i>base</i>.'),
    ('Atendimento, check-in dos passeios e saída dos quadriciclos. No bugre, buscamos na sua pousada se você estiver nas partes baixas de Arraial.',
     'Customer service, tour check-in and ATV departures. For buggy tours, we pick you up at your guesthouse if you\'re staying in the lower parts of Arraial.'),
    ('<span>Abrir no Maps</span>', '<span>Open in Maps</span>'),
    ('<b>5,0</b>', '<b>5.0</b>'),
    ('<span>+240 avaliações no Google</span>', '<span>240+ Google reviews</span>'),
    ('aria-label="Nota 5,0 de 5 no Google, com mais de 240 avaliações. Abrir no Google Maps"',
     'aria-label="Rated 5.0 out of 5 on Google, with 240+ reviews. Open in Google Maps"'),
    ('<span>Avisar que estou indo</span>', '<span>Let us know you\'re on your way</span>'),
    ('title="Mapa: Rua Rebeche', 'title="Map: Rua Rebeche'),

    # ---------- dúvidas ----------
    ('08 — Dúvidas', '08 — FAQ'),
    ('Antes de <i>partir</i>.', 'Before you <i>go</i>.'),
    ('Outra dúvida? Pergunte no WhatsApp →', 'Another question? Ask us on WhatsApp →'),
    ('Preciso saber mergulhar para o mergulho com cilindro?', 'Do I need diving experience for the scuba dive?'),
    ("Não precisa nem saber nadar. O equipamento está incluso e o instrutor guia o tour inteiro: são 30 minutos embaixo d'água, num passeio de 4 horas no total.",
     'You don\'t even need to know how to swim. The gear is included and the instructor guides the whole dive: 30 minutes underwater, on a 4-hour trip in total.'),
    ('A água é fria mesmo?', 'Is the water really cold?'),
    ('Por causa da ressurgência, a água de Arraial costuma ser mais fria que a de outras praias do Rio. Em compensação, é por isso que ela é tão transparente. ',
     'Because of upwelling, the water in Arraial is usually colder than at other beaches in Rio. This is also part of why it\'s so clear.'),
    ('Quem dirige o quadriciclo e o bugre?', 'Who drives the ATV and the buggy?'),
    ('No bugre, nosso motorista dirige e você só curte. No quadriciclo, você pilota acompanhado de um guia credenciado: precisa de habilitação de carro e sapato fechado (piloto e garupa). Crianças a partir de 10 anos.',
     'Our driver takes you on the buggy tour. On the ATV tour, you drive and a licensed guide accompanies you. To drive the ATV, you need a valid driver\'s license for a car. Both the driver and the passenger must wear closed-toe shoes. Children aged 10 and over.'),
    ('E se o tempo virar?', 'What if the weather turns?'),
    ('Segurança em primeiro lugar. O roteiro do barco e o do paramotor dependem do clima do dia, e o mergulho vai para o ponto com melhor visibilidade. O snorkel acontece mesmo com chuva; se a água estiver sem visibilidade, você pode reagendar ou pedir o reembolso.',
     'Safety first. The boat and paramotor routes depend on the day\'s weather, and the dive goes to the spot with the best visibility. Snorkeling goes ahead even if it rains. If there\'s no visibility underwater, you can reschedule or request a refund.'),
    ('Como funciona o pagamento?', 'How does payment work?'),
    ('Dinheiro ou Pix. Cartão também é aceito: consulte o valor. Algumas taxas são pagas à parte: embarque no porto (R$ 15 por pessoa, no barco e no mergulho) e entrada na Ponta da Alcaira (R$ 15, no Bugre Arubinha).',
     'Cash or Pix. We also accept cards: ask us about card pricing. Some fees are paid separately: port boarding (R$ 15 per person, on the boat tour and the dive) and Ponta da Alcaira entry (R$ 15, on the Arubinha buggy tour).'),
    ('Vocês buscam na pousada?', 'Can you pick me up at my guesthouse?'),
    ('No bugre, sim: buscamos na pousada se você estiver hospedado nas partes baixas de Arraial. Para o barco e o mergulho, o check-in é na nossa agência, 40 a 60 minutos antes da saída.',
     'For buggy tours, yes: we pick you up if you\'re staying in the lower parts of Arraial. For the boat tour and the dive, check-in is at our office, 40 to 60 minutes before departure.'),
    ('Dá para fazer mais de um passeio no mesmo dia?', 'Can I do more than one tour on the same day?'),
    ('Dá sim! Barco de manhã e bugre no fim da tarde é um clássico. Marque os dois na reserva que a gente encaixa os horários.',
     'Sure! A morning boat tour followed by a sunset buggy ride is a classic combination. Select both tours and we\'ll coordinate the times.'),

    # ---------- rodapé ----------
    ('<p class="mono">Bora?</p>', '<p class="mono">Shall we?</p>'),
    ('<span>Chama a</span>', '<span>Message</span>'),
    ('<b>Passeios</b>', '<b>Tours</b>'),
    ('Barco · Mergulho · Snorkel<br>Bugre · Arubinha · Quadriciclo · Paramotor', 'Boat · Scuba · Snorkel<br>Buggy · Arubinha · ATV · Paramotor'),
    ('<b>Contato</b>', '<b>Contact</b>'),
    ('aria-label="Conversar no WhatsApp"', 'aria-label="Chat on WhatsApp"'),
]


def main():
    spec = importlib.util.spec_from_file_location("traducao", os.path.join(RAIZ, "ferramentas", "traducao.py"))
    traducao = importlib.util.module_from_spec(spec); spec.loader.exec_module(traducao)
    traducao.gerar("en", PARES)


if __name__ == "__main__":
    main()
