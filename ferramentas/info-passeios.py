"""Painéis de informações dos cards de passeios (português, espanhol e inglês).

Uso:  python ferramentas/info-passeios.py
- Coloca (ou atualiza) o painel de informações de cada card no index.html.
- O gerar-es.py e o gerar-en.py usam este mesmo arquivo para montar os painéis traduzidos.
Para mudar uma informação: edite a lista PASSEIOS abaixo e rode este script, o gerar-es.py e o gerar-en.py.
Cada texto é um trio (português, espanhol, inglês). Um texto sozinho (sem parênteses) vale para os três.
"""
import io, os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PAGAMENTO = ("Dinheiro ou Pix · cartão: consulte o valor", "Efectivo o Pix · Para pagar con tarjeta, consulta el precio",
             "Cash or Pix · Ask about card pricing")
INCLUSO = ("Incluso", "Incluido", "Included")
BOM_SABER = ("Bom saber", "Ten en cuenta", "Good to know")
ROTEIRO = ("Roteiro", "Recorrido", "Route")
DURACAO = ("Duração", "Duración", "Duration")
SAIDAS = ("Saídas", "Salidas", "Departures")
LOCAL = ("Local", "Lugar", "Where")
NAO_NADAR = ("<b>Não precisa saber nadar</b>", "<b>No hace falta saber nadar</b>", "<b>No need to know how to swim</b>")
EMBARQUE = ("<b>Taxa de embarque no porto:</b> R$ 15 por pessoa, à parte",
            "<b>Tasa de embarque en el puerto:</b> R$ 15 por persona, aparte",
            "<b>Port boarding fee:</b> R$ 15 per person, paid separately")
VALORES_BUGRE = ("Valor por bugre", "Precio por buggy", "Price per buggy")
BUGRE_VALORES = lambda a, b, c: [(("2 pessoas", "2 personas", "2 people"), a), (("3 pessoas", "3 personas", "3 people"), b),
                                 (("4 pessoas", "4 personas", "4 people"), c)]
BUGRE_INCLUSO = [
    ("Nosso motorista dirige", "Nuestro conductor maneja", "Driver included"),
    ("Som do jeito que você quiser", "Música a tu gusto", "Your choice of music"),
    ("Assistência de fotos grátis", "Te ayudamos con las fotos, sin costo", "We'll help you take photos at no extra charge"),
    ("Buscamos na pousada (partes baixas de Arraial)", "Te buscamos en la posada (parte baja de Arraial)",
     "Pick-up at your guesthouse (lower parts of Arraial)"),
]
BUGRE_SABER = [
    ("Até 4 pessoas por bugre, contando crianças", "Hasta 4 personas por buggy, niños incluidos", "Up to 4 people per buggy, kids included"),
    ("Cor do bugre conforme a disponibilidade do dia", "Color del buggy según la disponibilidad del día", "Buggy color depends on the day's availability"),
]

# dados: (rótulo, valor) · secoes: (título, tipo, conteúdo) com tipo roteiro | lista | texto | valores
PASSEIOS = {
    "barco": {
        "dados": [(("Saída", "Salida", "Departure"), ("11h", "A las 11:00", "11 am")), (DURACAO, ("4 a 5 h", "4 a 5 h", "4 to 5 h")),
                  ("Check-in", ("40 a 60 min antes", "40 a 60 min antes", "40 to 60 min before"))],
        "secoes": [
            (ROTEIRO, "roteiro", ["Prainhas do Pontal do Atalaia", "Ilha do Farol", "Enseada do Forno", "Pedra do Gorila",
                                  "Fenda de Nossa Senhora", ("Impacto do Meteoro", "Impacto del Meteoro", "Meteor Impact"), "Gruta Azul"]),
            (INCLUSO, "lista", [("Barco com tobogã", "Barco con tobogán", "Boat with a water slide"),
                                ("Água mineral liberada", "Agua mineral libre", "Free mineral water")]),
            (BOM_SABER, "lista", [
                EMBARQUE,
                ("Bar a bordo com petiscos, refrigerante, cerveja e caipirinha (à parte)",
                 "Bar a bordo con snacks, refrescos, cerveza y caipiriña (aparte)",
                 "Bar on board with snacks, sodas, beer and caipirinhas (paid separately)"),
                ("O roteiro pode mudar conforme o clima do dia", "El recorrido puede cambiar según el clima del día",
                 "The route may change with the day's weather"),
            ]),
        ],
    },
    "cilindro": {
        "dados": [("Check-in", ("8h na agência", "A las 8:00 en la agencia", "8 am at our office")),
                  (("Embarque", "Embarque", "Boarding"), ("9h", "A las 9:00", "9 am")),
                  (DURACAO, ("4 h no total", "4 h en total", "4 h in total")), (("Debaixo d'água", "Bajo el agua", "Underwater"), "30 min")],
        "secoes": [
            (LOCAL, "texto", ("Ilha dos Porcos, ou o ponto com melhor visibilidade no dia.", "Ilha dos Porcos, o el punto con mejor visibilidad del día.",
                              "Ilha dos Porcos, or wherever visibility is best that day.")),
            (INCLUSO, "lista", [("Todo o equipamento", "Todo el equipo", "All the gear"),
                                ("Tour guiado pelo instrutor", "Recorrido guiado por el instructor", "Instructor-led dive"),
                                ("Embarcação de 2 andares", "Embarcación de dos cubiertas", "Two-deck boat")]),
            (BOM_SABER, "lista", [
                NAO_NADAR, EMBARQUE,
                ("Fotos subaquáticas profissionais, à parte: R$ 90 a R$ 100, enviadas em até 78h",
                 "Fotos submarinas profesionales, aparte: R$ 90 a R$ 100. Se envían en un plazo máximo de 78 horas",
                 "Professional underwater photos cost extra: R$ 90 to R$ 100. Sent within 78 hours"),
            ]),
        ],
    },
    "snorkel": {
        "dados": [(DURACAO, ("1h30", "1 h 30 min", "1 hr 30 min")), (LOCAL, ("Prainha ou Graçainha", "Prainha o Graçainha", "Prainha or Graçainha"))],
        "secoes": [
            (("Como funciona", "Cómo funciona", "How it works"), "texto", (
                "Aula introdutória e adaptação na beira da praia, com instruções e treino. Depois, a bancada de corais para fotos e contemplação. O local depende da maré.",
                "Clase introductoria y práctica en la orilla, con instrucciones. Después, iremos al arrecife de coral para observar la vida marina y tomar fotos. El lugar depende de la marea.",
                "Start with a short lesson and practice in shallow water. Then head to the coral reef to take photos and observe marine life. The spot depends on the tide.")),
            (INCLUSO, "lista", [("Instrutor com você na água", "Instructor contigo en el agua", "An instructor with you in the water"),
                                ("Fotos de cortesia", "Fotos de cortesía", "Complimentary photos")]),
            (BOM_SABER, "lista", [
                NAO_NADAR,
                ("Acontece mesmo com chuva", "Se realiza incluso si llueve", "It goes ahead even if it rains"),
                ("Água sem visibilidade? Você reagenda ou pede o reembolso",
                 "Si no hay visibilidad en el agua, puedes cambiar la fecha o solicitar un reembolso",
                 "If there's no visibility underwater, you can reschedule or request a refund"),
            ]),
        ],
    },
    "bugre": {
        "dados": [(SAIDAS, ("8h · 10h30 · 13h30 · 16h30", "8:00 · 10:30 · 13:30 · 16:30", "8:00 am · 10:30 am · 1:30 pm · 4:30 pm")), (DURACAO, "2 h")],
        "secoes": [
            (ROTEIRO, "roteiro", ["Mirante da Prainha", "Curvinha do Pontal", "Praia do Pontal",
                                  ("Lagoa Vermelha e Praia do Foguete", "Lagoa Vermelha y Praia do Foguete", "Lagoa Vermelha and Praia do Foguete"),
                                  "Praia Grande"]),
            (VALORES_BUGRE, "valores", BUGRE_VALORES("R$ 300", "R$ 350", "R$ 400")),
            (INCLUSO, "lista", BUGRE_INCLUSO),
            (BOM_SABER, "lista", BUGRE_SABER),
        ],
    },
    "arubinha": {
        "dados": [(SAIDAS, ("7h · 14h", "7:00 · 14:00", "7:00 am · 2:00 pm")),
                  (DURACAO, ("4 h, com ida e volta", "4 h, ida y vuelta incluidas", "4 h, round trip included"))],
        "secoes": [
            (ROTEIRO, "roteiro", ["Mirante da Prainha", "Pórtico de Arraial", "Ponta da Alcaira",
                                  ("Quiosque da Andréia, Caranguejo ou similar (Monte Alto)", "Quiosco de Andréia, Caranguejo o similar (Monte Alto)",
                                   "Quiosque da Andréia, Caranguejo or similar (Monte Alto)")]),
            (VALORES_BUGRE, "valores", BUGRE_VALORES("R$ 650", "R$ 700", "R$ 800")),
            (INCLUSO, "lista", BUGRE_INCLUSO),
            (BOM_SABER, "lista", [("<b>Entrada na Ponta da Alcaira:</b> R$ 15, à parte", "<b>Entrada a la Ponta da Alcaira:</b> R$ 15, aparte",
                                   "<b>Ponta da Alcaira entry:</b> R$ 15, paid separately")] + BUGRE_SABER),
        ],
    },
    "quadri": {
        "dados": [(SAIDAS, ("8h · 10h30 · 13h30 · 16h30", "8:00 · 10:30 · 13:30 · 16:30", "8:00 am · 10:30 am · 1:30 pm · 4:30 pm")), (DURACAO, "2 h"),
                  ("Check-in", ("40 min antes, na base", "40 min antes, en la base", "40 min before, at our base"))],
        "secoes": [
            (ROTEIRO, "roteiro", ["Rebeche", ("Ruína da Álcalis", "Ruína da Álcalis", "Álcalis ruins"), "Trilha da Pedreira", "Lagoa Rosada",
                                  "Ponte Caída", "Enseada do Gabriel", "Trilha Nova",
                                  ("Panorâmico do Pórtico", "Panorámico del Pórtico", "Pórtico lookout"),
                                  ("Trilhas off-road 4x4", "Senderos off-road 4x4", "4x4 off-road trails"), "Praia Grande"]),
            (INCLUSO, "lista", [("Guia credenciado", "Guía acreditado", "Licensed guide"), ("Banheiro e chuveirão", "Baño y ducha", "Restroom and shower"),
                                ("Assistência de fotos grátis (no seu celular)", "Te ayudamos con las fotos en tu celular, sin costo",
                                 "We'll help you take photos on your phone at no extra charge")]),
            (BOM_SABER, "lista", [
                ("<b>Valor por quadri</b>, até 2 pessoas (piloto e garupa)", "<b>Precio por cuatri</b>, hasta 2 personas (conductor y acompañante)",
                 "<b>Price per ATV</b>, up to 2 people (driver and passenger)"),
                ("<b>Obrigatório:</b> CNH de carro e sapato fechado (piloto e garupa)",
                 "<b>Para conducir el cuatriciclo</b> necesitas una licencia de conducir válida para automóviles. Tanto el conductor como el acompañante deben llevar calzado cerrado",
                 "<b>To drive the ATV,</b> you need a valid driver's license for a car. Both the driver and the passenger must wear closed-toe shoes"),
                ("Crianças a partir de 10 anos", "Niños a partir de 10 años", "Children aged 10 and over"),
                ("Automático ou semiautomático, conforme disponibilidade", "Automático o semiautomático, según disponibilidad",
                 "Automatic or semi-automatic, depending on availability"),
                ("Fotos com o aparelho do guia: à parte, direto com ele",
                 "Las fotos con la cámara del guía se pagan aparte, directamente al guía",
                 "Photos taken with the guide's camera cost extra. Pay the guide directly"),
            ]),
        ],
    },
    "paramotor": {
        "dados": [(("Voo", "Vuelo", "Flight"), ("cerca de 15 min", "unos 15 min", "about 15 min")),
                  (("Valor", "Precio", "Price"), ("por pessoa", "por persona", "per person"))],
        "secoes": [
            (("Onde", "Dónde", "Where"), "texto", ("Sobre a Praia Grande ou a Praia do Pontal, conforme o clima do dia.",
                                                   "Sobre la Praia Grande o la Praia do Pontal, según el clima del día.",
                                                   "Over Praia Grande or Praia do Pontal, depending on the day's weather.")),
            (INCLUSO, "lista", [("Voo duplo com instrutor", "Vuelo biplaza con instructor", "Tandem flight with an instructor")]),
            (BOM_SABER, "lista", [("Fotos e vídeos à parte (consulte o valor)", "Fotos y videos aparte (consulta el precio)",
                                   "Photos and videos cost extra (ask us for the price)"),
                                  ("O roteiro do voo depende das condições do tempo", "La ruta del vuelo depende de las condiciones del tiempo",
                                   "The flight route depends on the weather")]),
        ],
    },
}

LINGUAS = {"pt": 0, "es": 1, "en": 2}


def _t(x, i):
    """Texto no idioma i (0 = pt, 1 = es, 2 = en). Uma string sozinha vale para os três."""
    return x if isinstance(x, str) else x[i]


def painel(pid, lang="pt"):
    i = LINGUAS[lang]
    p = PASSEIOS[pid]
    ind = "              "
    h = [f'            <div class="card__info" id="info-{pid}" data-info-painel><div class="info__rolagem" data-info-rolagem>',
         f'{ind}<dl class="info__dados">']
    for rot, val in p["dados"]:
        h.append(f'{ind}  <div><dt>{_t(rot, i)}</dt><dd>{_t(val, i)}</dd></div>')
    h.append(f'{ind}</dl>')
    for tit, tipo, cont in p["secoes"]:
        h.append(f'{ind}<div class="info__bloco">')
        h.append(f'{ind}  <h4>{_t(tit, i)}</h4>')
        if tipo == "roteiro":
            h.append(f'{ind}  <p class="info__roteiro">' + " <i>·</i> ".join(f"<span>{_t(x, i)}</span>" for x in cont) + "</p>")
        elif tipo == "texto":
            h.append(f'{ind}  <p>{_t(cont, i)}</p>')
        elif tipo == "lista":
            h.append(f'{ind}  <ul>' + "".join(f"<li>{_t(x, i)}</li>" for x in cont) + "</ul>")
        elif tipo == "valores":
            h.append(f'{ind}  <ul class="info__valores">' + "".join(f"<li><span>{_t(k, i)}</span><b>{_t(v, i)}</b></li>" for k, v in cont) + "</ul>")
        h.append(f'{ind}</div>')
    h.append(f'{ind}<p class="info__pagamento">{_t(PAGAMENTO, i)}</p>')
    h.append(f'            </div></div><!-- /info-{pid} -->')
    return "\n".join(h)


RE_PAINEL = r'            <div class="card__info" id="info-{pid}"[\s\S]*?<!-- /info-{pid} -->'


def aplicar(html, lang="pt"):
    """Coloca ou troca o painel e o botão "Informações" de cada card."""
    for pid in PASSEIOS:
        novo = painel(pid, lang)
        padrao = RE_PAINEL.format(pid=pid)
        if re.search(padrao, html):
            html = re.sub(padrao, lambda m: novo, html, count=1)
        else:
            ini = html.index(f'data-card="{pid}"')
            fim = html.index("\n          </article>", ini)
            html = html[:fim] + "\n" + novo + html[fim:]
        # botão Informações no topo do card (só no índice em português; os geradores traduzem o rótulo)
        ini = html.index(f'data-card="{pid}"')
        topo = html.index('<div class="card__topo">', ini)
        if 'data-info ' not in html[topo:topo + 300]:
            html = html[:topo] + ('<div class="card__topo"><button class="card__info-botao" type="button" data-info '
                                  f'aria-expanded="false" aria-controls="info-{pid}"><i aria-hidden="true">i</i><span>Informações</span></button>') \
                   + html[topo + len('<div class="card__topo">'):]
    return html


if __name__ == "__main__":
    caminho = os.path.join(RAIZ, "index.html")
    s = io.open(caminho, encoding="utf-8").read()
    io.open(caminho, "w", encoding="utf-8", newline="\n").write(aplicar(s, "pt"))
    print(f"Painéis de informações atualizados em {len(PASSEIOS)} cards.")
