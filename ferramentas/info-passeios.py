"""Painéis de informações dos cards de passeios (português e espanhol).

Uso:  python ferramentas/info-passeios.py
- Coloca (ou atualiza) o painel de informações de cada card no index.html.
- O gerar-es.py usa este mesmo arquivo para montar os painéis em espanhol.
Para mudar uma informação: edite a lista PASSEIOS abaixo e rode este script e o gerar-es.py.
Cada texto é um par (português, espanhol).
"""
import io, os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PAGAMENTO = ("Dinheiro ou Pix · cartão: consulte o valor", "Efectivo o Pix · tarjeta: consulta el valor")
INCLUSO = ("Incluso", "Incluido")
BOM_SABER = ("Bom saber", "Bueno saber")
ROTEIRO = ("Roteiro", "Recorrido")
VALORES_BUGRE = ("Valor por bugre", "Precio por buggy")
BUGRE_VALORES = lambda a, b, c: [(("2 pessoas", "2 personas"), a), (("3 pessoas", "3 personas"), b), (("4 pessoas", "4 personas"), c)]
BUGRE_INCLUSO = [
    ("Nosso motorista dirige", "Nuestro conductor maneja"),
    ("Som do jeito que você quiser", "Música a tu gusto"),
    ("Assistência de fotos grátis", "Ayuda con las fotos, gratis"),
    ("Buscamos na pousada (partes baixas de Arraial)", "Te buscamos en la posada (parte baja de Arraial)"),
]

# dados: (rótulo, valor) · secoes: (título, tipo, conteúdo) com tipo roteiro | lista | texto | valores
PASSEIOS = {
    "barco": {
        "dados": [(("Saída", "Salida"), ("11h", "11 h")), (("Duração", "Duración"), ("4 a 5 h", "4 a 5 h")),
                  (("Check-in", "Check-in"), ("40 a 60 min antes", "40 a 60 min antes"))],
        "secoes": [
            (ROTEIRO, "roteiro", ["Prainhas do Pontal do Atalaia", "Ilha do Farol", "Enseada do Forno", "Pedra do Gorila",
                                  ("Fenda de Nossa Senhora", "Fenda de Nossa Senhora"), ("Impacto do Meteoro", "Impacto del Meteoro"), ("Gruta Azul", "Gruta Azul")]),
            (INCLUSO, "lista", [("Barco com tobogã", "Barco con tobogán"), ("Água mineral liberada", "Agua mineral libre")]),
            (BOM_SABER, "lista", [
                ("<b>Taxa de embarque no porto:</b> R$ 15 por pessoa, à parte", "<b>Tasa de embarque en el puerto:</b> R$ 15 por persona, aparte"),
                ("Bar a bordo com petiscos, refrigerante, cerveja e caipirinha (à parte)", "Bar a bordo con picoteo, refrescos, cerveza y caipiriña (aparte)"),
                ("O roteiro pode mudar conforme o clima do dia", "El recorrido puede cambiar según el clima del día"),
            ]),
        ],
    },
    "cilindro": {
        "dados": [(("Check-in", "Check-in"), ("8h na agência", "8 h en la agencia")), (("Embarque", "Embarque"), ("9h", "9 h")),
                  (("Duração", "Duración"), ("4 h no total", "4 h en total")), (("Debaixo d'água", "Bajo el agua"), ("30 min", "30 min"))],
        "secoes": [
            (("Local", "Lugar"), "texto", ("Ilha dos Porcos, ou o ponto com melhor visibilidade no dia.", "Ilha dos Porcos, o el punto con mejor visibilidad del día.")),
            (INCLUSO, "lista", [("Todo o equipamento", "Todo el equipo"), ("Tour guiado pelo instrutor", "Recorrido guiado por el instructor"),
                                ("Embarcação de 2 andares", "Embarcación de 2 pisos")]),
            (BOM_SABER, "lista", [
                ("<b>Não precisa saber nadar</b>", "<b>No hace falta saber nadar</b>"),
                ("<b>Taxa de embarque no porto:</b> R$ 15 por pessoa, à parte", "<b>Tasa de embarque en el puerto:</b> R$ 15 por persona, aparte"),
                ("Fotos subaquáticas profissionais, à parte: R$ 90 a R$ 100, enviadas em até 78h",
                 "Fotos submarinas profesionales, aparte: R$ 90 a R$ 100, enviadas en hasta 78 h"),
            ]),
        ],
    },
    "snorkel": {
        "dados": [(("Duração", "Duración"), ("1h30", "1 h 30")), (("Local", "Lugar"), ("Prainha ou Graçainha", "Prainha o Graçainha"))],
        "secoes": [
            (("Como funciona", "Cómo funciona"), "texto", (
                "Aula introdutória e adaptação na beira da praia, com instruções e treino. Depois, a bancada de corais para fotos e contemplação. O local depende da maré.",
                "Clase introductoria y adaptación en la orilla, con instrucciones y práctica. Después, el banco de corales para fotos y contemplación. El lugar depende de la marea.")),
            (INCLUSO, "lista", [("Instrutor com você na água", "Instructor contigo en el agua"), ("Fotos de cortesia", "Fotos de cortesía")]),
            (BOM_SABER, "lista", [
                ("<b>Não precisa saber nadar</b>", "<b>No hace falta saber nadar</b>"),
                ("Acontece mesmo com chuva", "Se hace incluso con lluvia"),
                ("Água sem visibilidade? Você reagenda ou pede o reembolso", "¿Agua sin visibilidad? Reprogramas o pides el reembolso"),
            ]),
        ],
    },
    "bugre": {
        "dados": [(("Saídas", "Salidas"), ("8h · 10h30 · 13h30 · 16h30", "8 h · 10:30 · 13:30 · 16:30")), (("Duração", "Duración"), ("2 h", "2 h"))],
        "secoes": [
            (ROTEIRO, "roteiro", ["Mirante da Prainha", "Curvinha do Pontal", "Praia do Pontal", ("Lagoa Vermelha e Praia do Foguete", "Lagoa Vermelha y Praia do Foguete"), "Praia Grande"]),
            (VALORES_BUGRE, "valores", BUGRE_VALORES("R$ 300", "R$ 350", "R$ 400")),
            (INCLUSO, "lista", BUGRE_INCLUSO),
            (BOM_SABER, "lista", [("Até 4 pessoas por bugre, contando crianças", "Hasta 4 personas por buggy, niños incluidos"),
                                  ("Cor do bugre conforme a disponibilidade do dia", "Color del buggy según la disponibilidad del día")]),
        ],
    },
    "arubinha": {
        "dados": [(("Saídas", "Salidas"), ("7h · 14h", "7 h · 14 h")), (("Duração", "Duración"), ("4 h, com ida e volta", "4 h, ida y vuelta incluidas"))],
        "secoes": [
            (ROTEIRO, "roteiro", ["Mirante da Prainha", ("Pórtico de Arraial", "Pórtico de Arraial"), "Ponta da Alcaira",
                                  ("Quiosque da Andréia, Caranguejo ou similar (Monte Alto)", "Quiosco de Andréia, Caranguejo o similar (Monte Alto)")]),
            (VALORES_BUGRE, "valores", BUGRE_VALORES("R$ 650", "R$ 700", "R$ 800")),
            (INCLUSO, "lista", BUGRE_INCLUSO),
            (BOM_SABER, "lista", [("<b>Entrada na Ponta da Alcaira:</b> R$ 15, à parte", "<b>Entrada a la Ponta da Alcaira:</b> R$ 15, aparte"),
                                  ("Até 4 pessoas por bugre, contando crianças", "Hasta 4 personas por buggy, niños incluidos"),
                                  ("Cor do bugre conforme a disponibilidade do dia", "Color del buggy según la disponibilidad del día")]),
        ],
    },
    "quadri": {
        "dados": [(("Saídas", "Salidas"), ("8h · 10h30 · 13h30 · 16h30", "8 h · 10:30 · 13:30 · 16:30")), (("Duração", "Duración"), ("2 h", "2 h")),
                  (("Check-in", "Check-in"), ("40 min antes, na base", "40 min antes, en la base"))],
        "secoes": [
            (ROTEIRO, "roteiro", ["Rebeche", ("Ruína da Álcalis", "Ruina da Álcalis"), "Trilha da Pedreira", "Lagoa Rosada", "Ponte Caída",
                                  "Enseada do Gabriel", "Trilha Nova", ("Panorâmico do Pórtico", "Panorámico del Pórtico"),
                                  ("Trilhas off-road 4x4", "Senderos off-road 4x4"), "Praia Grande"]),
            (INCLUSO, "lista", [("Guia credenciado", "Guía acreditado"), ("Banheiro e chuveirão", "Baño y ducha"),
                                ("Assistência de fotos grátis (no seu celular)", "Ayuda con las fotos, gratis (en tu celular)")]),
            (BOM_SABER, "lista", [
                ("<b>Valor por quadri</b>, até 2 pessoas (piloto e garupa)", "<b>Precio por cuatri</b>, hasta 2 personas (conductor y acompañante)"),
                ("<b>Obrigatório:</b> CNH de carro e sapato fechado (piloto e garupa)", "<b>Obligatorio:</b> licencia de conducir de auto y calzado cerrado (los dos)"),
                ("Crianças a partir de 10 anos", "Niños desde 10 años"),
                ("Automático ou semiautomático, conforme disponibilidade", "Automático o semiautomático, según disponibilidad"),
                ("Fotos com o aparelho do guia: à parte, direto com ele", "Fotos con la cámara del guía: aparte, directo con él"),
            ]),
        ],
    },
    "paramotor": {
        "dados": [(("Voo", "Vuelo"), ("cerca de 15 min", "unos 15 min")), (("Valor", "Precio"), ("por pessoa", "por persona"))],
        "secoes": [
            (("Onde", "Dónde"), "texto", ("Sobre a Praia Grande ou a Praia do Pontal, conforme o clima do dia.",
                                          "Sobre la Praia Grande o la Praia do Pontal, según el clima del día.")),
            (INCLUSO, "lista", [("Voo duplo com instrutor", "Vuelo biplaza con instructor")]),
            (BOM_SABER, "lista", [("Fotos e vídeos à parte (consulte o valor)", "Fotos y videos aparte (consulta el valor)"),
                                  ("O roteiro do voo depende das condições do tempo", "La ruta del vuelo depende de las condiciones del tiempo")]),
        ],
    },
}


def _t(x, i):
    """Texto no idioma i (0 = pt, 1 = es). Uma string sozinha vale para os dois."""
    return x if isinstance(x, str) else x[i]


def painel(pid, lang="pt"):
    i = 0 if lang == "pt" else 1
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
        # botão Informações no topo do card (só no índice em português; o gerar-es traduz o rótulo)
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
