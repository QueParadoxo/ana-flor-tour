"""Gera es/index.html (versão em espanhol) a partir de index.html.

Uso:  python ferramentas/gerar-es.py
Rode de novo sempre que mudar algum texto no index.html em português.
Se um texto da lista abaixo não for encontrado, o script para e mostra qual foi:
aí é só atualizar o par (português, espanhol) correspondente.
Os textos do JavaScript (reserva, mensagem do WhatsApp) ficam em js/main.js, no objeto T.
Painéis "Informações": ferramentas/info-passeios.py. Seletor de idioma e caminhos: ferramentas/traducao.py.
"""
import os, importlib.util

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (português, espanhol) — trocados em todas as ocorrências, nesta ordem
PARES = [
    # ---------- cabeçalho do documento ----------
    ('<html lang="pt-BR">', '<html lang="es">'),
    ('<title>Ana Flor Tour · Arraial do Cabo por terra, mar e ar</title>',
     '<title>Ana Flor Tour · Arraial do Cabo por tierra, mar y aire</title>'),
    ('content="Passeios de barco, mergulho com cilindro, snorkel, bugre, quadriciclo e paramotor em Arraial do Cabo, RJ. Monte seu passeio e reserve pelo WhatsApp."',
     'content="Paseos en barco, buceo con tanque, snorkel, buggy, cuatriciclo y paramotor en Arraial do Cabo, Río de Janeiro, Brasil. Arma tu paseo y reserva por WhatsApp."'),
    ('content="Terra, mar e ar no Caribe brasileiro."', 'content="Tierra, mar y aire en el Caribe brasileño."'),

    # ---------- topo e menu ----------
    ('aria-label="Instagram da Ana Flor Tour (@anaflortour.oficial)" title="@anaflortour.oficial no Instagram"',
     'aria-label="Instagram de Ana Flor Tour (@anaflortour.oficial)" title="@anaflortour.oficial en Instagram"'),
    ('<a href="#passeios">Passeios</a>', '<a href="#passeios">Paseos</a>'),
    ('<a href="#mergulho">Mergulho</a>', '<a href="#mergulho">Buceo</a>'),
    ('<a href="#onde">Onde estamos</a>', '<a href="#onde">Dónde estamos</a>'),
    ('aria-label="Abrir menu"', 'aria-label="Abrir menú"'),
    ('<nav aria-label="Menu">', '<nav aria-label="Menú">'),
    ('<span>Chamar no WhatsApp</span>', '<span>Escribir por WhatsApp</span>'),

    # ---------- mensagens prontas do WhatsApp ----------
    ('data-whats="Olá! Vim pelo site e quero saber dos passeios."', 'data-whats="¡Hola! Vengo del sitio web y quiero saber de los paseos."'),
    ('data-whats="Olá! Vim pelo site e quero montar um passeio."', 'data-whats="¡Hola! Vengo del sitio web y quiero armar un paseo."'),
    ('data-whats="Olá! Vim pelo site."', 'data-whats="¡Hola! Vengo del sitio web."'),
    ('data-whats="Olá! Estou indo até a base de vocês na Rua Rebeche."', 'data-whats="¡Hola! Voy camino a su base en la Rua Rebeche."'),
    ('data-whats="Olá! Tenho uma dúvida sobre os passeios."', 'data-whats="¡Hola! Tengo una pregunta sobre los paseos."'),

    # ---------- hero ----------
    ('<span class="linha"><span>Terra,</span></span>', '<span class="linha"><span>Tierra,</span></span>'),
    ('<span class="linha"><span>ar<b class="ponto">.</b></span></span>', '<span class="linha"><span>aire<b class="ponto">.</b></span></span>'),
    ('Barco, mergulho, bugre, quadriciclo e paramotor no <em>Caribe brasileiro</em>.',
     'Barco, buceo, buggy, cuatriciclo y paramotor en el <em>Caribe brasileño</em>.'),
    ('Você escolhe o elemento, a gente cuida do resto.', 'Tú eliges el elemento, nosotros nos encargamos del resto.'),
    ('<span>Montar meu passeio</span>', '<span>Armar mi paseo</span>'),
    ('<span>Ver os 7 passeios</span>', '<span>Ver los 7 paseos</span>'),
    ('aria-label="Rolar para baixo"><span>role</span>', 'aria-label="Desplazar hacia abajo"><span>baja</span>'),

    # ---------- elementos ----------
    ('01 — Escolha seu elemento', '01 — Elige tu elemento'),
    ('Três jeitos de <i>sentir</i> Arraial.', 'Tres formas de <i>sentir</i> Arraial.'),
    ('data-preencher>Terra</span>', 'data-preencher>Tierra</span>'),
    ('data-preencher>Ar</span>', 'data-preencher>Aire</span>'),
    ('<span>Bugre · Quadriciclo</span>', '<span>Buggy · Cuatriciclo</span>'),
    ('Lagoas, mirantes, trilhas 4x4 e as águas rasas do Arubinha.', 'Lagunas, miradores, senderos 4x4 y las aguas poco profundas de Arubinha.'),
    ('<span>Barco · Snorkel · Cilindro</span>', '<span>Barco · Snorkel · Buceo</span>'),
    ('Água transparente, tartarugas e a capital do mergulho no Brasil.', 'Agua transparente, tortugas y la capital del buceo de Brasil.'),
    ('Arraial inteira lá de cima: lagoas, dunas e os dois mares.', 'Todo Arraial desde arriba: lagunas, dunas y los dos mares.'),

    # ---------- passeios ----------
    ('02 — Passeios', '02 — Paseos'),
    ('Sete passeios, <i>um só</i> contato.', 'Siete paseos, <i>un solo</i> contacto.'),
    ('<span class="so-mouse">Passe o mouse num card para ver tudo sobre o passeio.</span><span class="so-toque">Toque em <b>Informações</b> para ver tudo sobre o passeio.</span> Em <b>Quero esse</b>, ele entra na sua reserva.',
     '<span class="so-mouse">Pasa el mouse sobre una tarjeta para ver los detalles del paseo.</span><span class="so-toque">Toca <b>Información</b> para ver los detalles del paseo.</span> Selecciona <b>Lo quiero</b> para añadir el paseo a tu reserva.'),
    ('<span>Informações</span>', '<span>Información</span>'),
    ('<span class="etiqueta">Terra</span>', '<span class="etiqueta">Tierra</span>'),
    ('<span class="etiqueta">Ar</span>', '<span class="etiqueta">Aire</span>'),
    ('<span>Quero esse</span>', '<span>Lo quiero</span>'),
    ('<span>/pessoa</span>', '<span>/persona</span>'),
    ('<span>/bugre</span>', '<span>/buggy</span>'),
    ('<span>/quadri</span>', '<span>/cuatri</span>'),
    ('<small>2 a 4 pessoas · a partir de</small>', '<small>2 a 4 personas · desde</small>'),
    ('<small>até 2 pessoas</small>', '<small>hasta 2 personas</small>'),
    ('<h3 class="card__titulo">Passeio de barco</h3>', '<h3 class="card__titulo">Paseo en barco</h3>'),
    ('<li>Ilha do Farol, Gruta Azul e Pedra do Gorila</li>', '<li>Ilha do Farol, Gruta Azul y Pedra do Gorila</li>'),
    ('<li>Barco com tobogã e água mineral liberada</li>', '<li>Barco con tobogán y agua mineral libre</li>'),
    ('<li>Saída 11h · 4 a 5 horas</li>', '<li>Salida a las 11:00 · Duración de 4 a 5 horas</li>'),
    ('<h3 class="card__titulo">Mergulho com cilindro</h3>', '<h3 class="card__titulo">Buceo con tanque</h3>'),
    ('<li>Não precisa saber nadar</li>', '<li>No hace falta saber nadar</li>'),
    ('<li>Equipamento e instrutor inclusos</li>', '<li>Equipo e instructor incluidos</li>'),
    ("<li>Saída 9h · 30 min embaixo d'água</li>", '<li>Salida a las 9:00 · 30 min bajo el agua</li>'),
    ('<h3 class="card__titulo">Snorkel com tartarugas</h3>', '<h3 class="card__titulo">Snorkel con tortugas</h3>'),
    ('<li>Aula e adaptação na praia, com instrutor</li>', '<li>Clase y adaptación en la playa, con instructor</li>'),
    ('<li>1h30 · Prainha ou Graçainha</li>', '<li>1 h 30 min · Prainha o Graçainha</li>'),
    ('<small>fotos de cortesia</small>', '<small>fotos de cortesía</small>'),
    ('<h3 class="card__titulo">Bugre tradicional</h3>', '<h3 class="card__titulo">Buggy tradicional</h3>'),
    ('<li>Prainha, Pontal e Lagoa Vermelha</li>', '<li>Prainha, Pontal y Lagoa Vermelha</li>'),
    ('<li>Até 4 pessoas, com nosso motorista</li>', '<li>Hasta 4 personas, con nuestro conductor</li>'),
    ('<li>2 horas · 4 saídas por dia</li>', '<li>2 horas · 4 salidas por día</li>'),
    ('<h3 class="card__titulo">Bugre Arubinha</h3>', '<h3 class="card__titulo">Buggy Arubinha</h3>'),
    ('<li>Pórtico, Ponta da Alcaira e Monte Alto</li>', '<li>Pórtico, Ponta da Alcaira y Monte Alto</li>'),
    ('<li>4 horas · saídas 7h e 14h</li>', '<li>4 horas · salidas a las 7:00 y a las 14:00</li>'),
    ('<h3 class="card__titulo">Quadriciclo na trilha</h3>', '<h3 class="card__titulo">Cuatriciclo por senderos</h3>'),
    ('<li>Lagoa Rosada, Ruína da Álcalis e trilhas 4x4</li>', '<li>Lagoa Rosada, Ruína da Álcalis y senderos 4x4</li>'),
    ('<li>Guia credenciado, banheiro e chuveirão</li>', '<li>Guía acreditado, baño y ducha</li>'),
    ('<li>2 horas · precisa de CNH de carro</li>', '<li>2 horas · El conductor necesita licencia para automóviles</li>'),
    ('<h3 class="card__titulo">Voo de paramotor</h3>', '<h3 class="card__titulo">Vuelo en paramotor</h3>'),
    ('<li>Voo duplo com instrutor</li>', '<li>Vuelo biplaza con instructor</li>'),
    ('<li>Sobre a Praia Grande ou o Pontal</li>', '<li>Sobre la Praia Grande o el Pontal</li>'),
    ('<li>Fotos e vídeo à parte</li>', '<li>Fotos y videos aparte</li>'),
    ('<small>15 min de voo</small>', '<small>15 min de vuelo</small>'),
    ('Quer juntar <i>mais de um</i>?', '¿Quieres combinar <i>más de uno</i>?'),
    ('Combine terra, mar e ar no mesmo dia. A gente monta o roteiro.', 'Combina tierra, mar y aire en el mismo día. Nosotros armamos el itinerario.'),
    ('<span>Montar combo</span>', '<span>Armar combo</span>'),

    # ---------- imersão e profundímetro ----------
    ("03 — Debaixo d'água", '03 — Bajo el agua'),
    ('Gelada, <i>cristalina</i><br>e cheia de vida.', 'Fría, <i>cristalina</i><br>y llena de vida.'),
    ('A ressurgência traz água fria e limpa do fundo do oceano. Resultado: visibilidade de piscina, tartarugas',
     'La surgencia trae agua fría y limpia desde el fondo del océano. Resultado: visibilidad de piscina, tortugas'),
    ('e cardumes a poucos metros da superfície.', 'y cardúmenes a pocos metros de la superficie.'),
    ('<span class="medidor__rotulo mono">profundidade</span>', '<span class="medidor__rotulo mono">profundidad</span>'),
    ('0 m · superfície', '0 m · superficie'),
    ('<h3>Saída de barco</h3>', '<h3>Salida en barco</h3>'),
    ('Check-in na agência às 8h e embarque às 9h, numa embarcação de dois andares.',
     'Check-in en la agencia a las 8:00 y embarque a las 9:00, en una embarcación de dos cubiertas.'),
    ('até 3 m · snorkel', 'hasta 3 m · snorkel'),
    ('<h3>Tartarugas de perto</h3>', '<h3>Tortugas de cerca</h3>'),
    ('Aula e adaptação na beira da praia, depois a bancada de corais da Prainha ou da Graçainha. Não precisa saber nadar, e as fotos são cortesia.',
     'Primero practicarás en la orilla. Después, irás al arrecife de coral de Prainha o Graçainha. No hace falta saber nadar, y las fotos son de cortesía.'),
    ('até 8 m · batismo', 'hasta 8 m · bautismo'),
    ('<h3>Primeiro mergulho com cilindro</h3>', '<h3>Primer buceo con tanque</h3>'),
    ("Não precisa nem saber nadar. São 30 minutos embaixo d'água, com o instrutor guiando o tour na Ilha dos Porcos ou onde a visibilidade estiver melhor no dia.",
     'Ni siquiera hace falta saber nadar. Son 30 minutos bajo el agua, con el instructor guiando el recorrido en la Ilha dos Porcos o donde haya mejor visibilidad ese día.'),
    ('18 m+ · credenciados', '18 m+ · buceadores certificados'),
    ('<h3>Paredões e naufrágios</h3>', '<h3>Paredes y barcos hundidos</h3>'),
    ('Para quem já tem credencial: os pontos que fizeram de Arraial a capital do mergulho.',
     'Para quienes ya tienen certificación: los puntos que hicieron de Arraial la capital del buceo.'),

    # ---------- terra (fim de tarde) ----------
    ('04 — Fim de tarde', '04 — Atardecer'),
    ('O pôr do sol fica <i>mais rosa</i> de bugre.', 'El atardecer es <i>más rosa</i> en buggy.'),
    ('Saída às 16h30, som do jeito que você quiser e o céu pegando fogo no fim do dia.',
     'Salida a las 16:30, la música que tú quieras y el cielo encendido al final del día.'),
    ('Prainha, Pontal, Lagoa Vermelha e Praia do Foguete em duas horas, com a gente no volante.',
     'Prainha, Pontal, Lagoa Vermelha y Praia do Foguete en dos horas, con nosotros al volante.'),
    ('<span>Reservar o bugre</span>', '<span>Reservar el buggy</span>'),

    # ---------- reserva ----------
    ('05 — Reserva em 1 minuto', '05 — Reserva en 1 minuto'),
    ('Monte. Envie. <i>Partiu.</i>', 'Arma. Envía. <i>¡Vamos!</i>'),
    ('Escolha os passeios, diga a data e quantas pessoas. A mensagem já vai pronta pro nosso WhatsApp.',
     'Elige los paseos, indica la fecha y dinos cuántas personas van. Revisa el mensaje antes de enviarlo por WhatsApp.'),
    ('O que você quer fazer?', '¿Qué quieres hacer?'),
    ('Quando e quantos?', '¿Cuándo y cuántos?'),
    ('<span>Data</span>', '<span>Fecha</span>'),
    ('<span id="rot-pessoas">Pessoas</span>', '<span id="rot-pessoas">Personas</span>'),
    ('aria-label="Menos uma pessoa"', 'aria-label="Una persona menos"'),
    ('aria-label="Mais uma pessoa"', 'aria-label="Una persona más"'),
    ('<span>Seu nome</span>', '<span>Tu nombre</span>'),
    ('placeholder="Como podemos te chamar?"', 'placeholder="¿Cómo te llamas?"'),
    ('<span>Algo mais? <small>(opcional)</small></span>', '<span>¿Algo más? <small>(opcional)</small></span>'),
    ('placeholder="Horário preferido, crianças no grupo, hotel…"', 'placeholder="Horario preferido, niños en el grupo, hotel…"'),
    ('<small>Estimativa</small>', '<small>Total estimado</small>'),
    ('<span>Enviar pelo WhatsApp</span>', '<span>Enviar por WhatsApp</span>'),
    ('Pagamento em dinheiro ou Pix (cartão: consulte o valor). A confirmação e o horário são combinados pelo WhatsApp.',
     'Pago en efectivo o Pix. Para pagar con tarjeta, consulta el precio. La confirmación y el horario se acuerdan por WhatsApp.'),
    ('aria-label="Prévia da mensagem"', 'aria-label="Vista previa del mensaje"'),
    ('Oi! Monte seu passeio aí do lado que a mensagem aparece aqui 🌸', '¡Hola! Arma tu paseo y el mensaje aparece aquí 🌸'),

    # ---------- quem somos ----------
    ('06 — Quem somos', '06 — Quiénes somos'),
    ('Uma flor <i>no meio</i> da areia.', 'Una flor <i>en medio</i> de la arena.'),
    ('A Ana Flor Tour nasceu em Arraial do Cabo para juntar num só lugar tudo o que a cidade tem de melhor:',
     'Ana Flor Tour nació en Arraial do Cabo para reunir en un solo lugar lo mejor de la ciudad:'),
    ('o mar mais transparente do Rio, dunas que parecem deserto e um céu que pede para ser visto de cima.',
     'el mar más transparente de Río, dunas que parecen un desierto y un cielo que pide ser visto desde arriba.'),
    ('A gente cuida de cada detalhe para você só aproveitar.', 'Nosotros cuidamos cada detalle para que tú solo disfrutes.'),
    ('<dd>passeios num só contato</dd>', '<dd>paseos en un solo contacto</dd>'),
    ('<dd>elementos: terra, mar e ar</dd>', '<dd>elementos: tierra, mar y aire</dd>'),
    ('<dd>saídas de bugre por dia</dd>', '<dd>salidas de buggy por día</dd>'),

    # ---------- onde estamos ----------
    ('07 — Onde estamos', '07 — Dónde estamos'),
    ('Passa na <i>base</i>.', 'Pasa por la <i>base</i>.'),
    ('Atendimento, check-in dos passeios e saída dos quadriciclos. No bugre, buscamos na sua pousada se você estiver nas partes baixas de Arraial.',
     'Atención, check-in de los paseos y salida de los cuatriciclos. En el buggy, te buscamos en tu posada si estás en la parte baja de Arraial.'),
    ('<span>Abrir no Maps</span>', '<span>Abrir en Maps</span>'),
    ('<span>+240 avaliações no Google</span>', '<span>+240 reseñas en Google</span>'),
    ('aria-label="Nota 5,0 de 5 no Google, com mais de 240 avaliações. Abrir no Google Maps"',
     'aria-label="Calificación de 5,0 sobre 5 en Google, con más de 240 reseñas. Abrir en Google Maps"'),
    ('<span>Avisar que estou indo</span>', '<span>Avisar que voy</span>'),

    # ---------- dúvidas ----------
    ('08 — Dúvidas', '08 — Preguntas'),
    ('Antes de <i>partir</i>.', 'Antes de <i>salir</i>.'),
    ('Outra dúvida? Pergunte no WhatsApp →', '¿Otra pregunta? Escríbenos por WhatsApp →'),
    ('Preciso saber mergulhar para o mergulho com cilindro?', '¿Necesito experiencia previa para bucear con tanque?'),
    ("Não precisa nem saber nadar. O equipamento está incluso e o instrutor guia o tour inteiro: são 30 minutos embaixo d'água, num passeio de 4 horas no total.",
     'Ni siquiera hace falta saber nadar. El equipo está incluido y el instructor guía todo el recorrido: son 30 minutos bajo el agua, en un paseo de 4 horas en total.'),
    ('A água é fria mesmo?', '¿El agua es fría de verdad?'),
    ('Por causa da ressurgência, a água de Arraial costuma ser mais fria que a de outras praias do Rio. Em compensação, é por isso que ela é tão transparente. ',
     'Por la surgencia, el agua de Arraial suele ser más fría que en otras playas de Río. Este fenómeno también contribuye a que el agua sea tan transparente.'),
    ('Quem dirige o quadriciclo e o bugre?', '¿Quién maneja el cuatriciclo y el buggy?'),
    ('No bugre, nosso motorista dirige e você só curte. No quadriciclo, você pilota acompanhado de um guia credenciado: precisa de habilitação de carro e sapato fechado (piloto e garupa). Crianças a partir de 10 anos.',
     'En el buggy, nuestro conductor se encarga de manejar. En el cuatriciclo, conduces tú y te acompaña un guía acreditado. Para conducir el cuatriciclo necesitas una licencia de conducir válida para automóviles. Tanto el conductor como el acompañante deben llevar calzado cerrado. Niños a partir de 10 años.'),
    ('E se o tempo virar?', '¿Y si cambia el clima?'),
    ('Segurança em primeiro lugar. O roteiro do barco e o do paramotor dependem do clima do dia, e o mergulho vai para o ponto com melhor visibilidade. O snorkel acontece mesmo com chuva; se a água estiver sem visibilidade, você pode reagendar ou pedir o reembolso.',
     'La seguridad es lo primero. El recorrido del barco y el del paramotor dependen del clima del día, y el buceo se hace en el punto con mejor visibilidad. La actividad de snorkel se realiza incluso si llueve. Si no hay visibilidad en el agua, puedes cambiar la fecha o solicitar un reembolso.'),
    ('Como funciona o pagamento?', '¿Cómo se paga?'),
    ('Dinheiro ou Pix. Cartão também é aceito: consulte o valor. Algumas taxas são pagas à parte: embarque no porto (R$ 15 por pessoa, no barco e no mergulho) e entrada na Ponta da Alcaira (R$ 15, no Bugre Arubinha).',
     'Efectivo o Pix. Para pagar con tarjeta, consulta el precio. Algunas tasas se pagan aparte: embarque en el puerto (R$ 15 por persona, en el barco y el buceo) y entrada a la Ponta da Alcaira (R$ 15, en el Buggy Arubinha).'),
    ('Vocês buscam na pousada?', '¿Me buscan en la posada?'),
    ('No bugre, sim: buscamos na pousada se você estiver hospedado nas partes baixas de Arraial. Para o barco e o mergulho, o check-in é na nossa agência, 40 a 60 minutos antes da saída.',
     'En el buggy, sí: te buscamos en la posada si te hospedas en la parte baja de Arraial. Para el barco y el buceo, el check-in es en nuestra agencia, 40 a 60 minutos antes de la salida.'),
    ('Dá para fazer mais de um passeio no mesmo dia?', '¿Puedo hacer más de un paseo el mismo día?'),
    ('Dá sim! Barco de manhã e bugre no fim da tarde é um clássico. Marque os dois na reserva que a gente encaixa os horários.',
     '¡Claro! Barco por la mañana y buggy al atardecer es un clásico. Marca los dos en la reserva y nosotros acomodamos los horarios.'),

    # ---------- rodapé ----------
    ('<p class="mono">Bora?</p>', '<p class="mono">¿Vamos?</p>'),
    ('<span>Chama a</span>', '<span>Habla con</span>'),
    ('<b>Passeios</b>', '<b>Paseos</b>'),
    ('Barco · Mergulho · Snorkel<br>Bugre · Arubinha · Quadriciclo · Paramotor', 'Barco · Buceo · Snorkel<br>Buggy · Arubinha · Cuatriciclo · Paramotor'),
    ('<b>Contato</b>', '<b>Contacto</b>'),
    ('aria-label="Conversar no WhatsApp"', 'aria-label="Hablar por WhatsApp"'),
]

def main():
    spec = importlib.util.spec_from_file_location("traducao", os.path.join(RAIZ, "ferramentas", "traducao.py"))
    traducao = importlib.util.module_from_spec(spec); spec.loader.exec_module(traducao)
    traducao.gerar("es", PARES)


if __name__ == "__main__":
    main()
