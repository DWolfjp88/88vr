from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("D", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DB", F + "DejaVuSans-Bold.ttf"))

GOLD = colors.HexColor("#9a7a2c")
RED = colors.HexColor("#c8102e")
H1 = ParagraphStyle("h1", fontName="DB", fontSize=22, leading=26, spaceAfter=6)
H2 = ParagraphStyle("h2", fontName="DB", fontSize=15, leading=19, textColor=RED, spaceBefore=14, spaceAfter=6)
H3 = ParagraphStyle("h3", fontName="DB", fontSize=11.5, leading=15, spaceBefore=8, spaceAfter=3)
B = ParagraphStyle("b", fontName="D", fontSize=10.5, leading=14.5)
C = ParagraphStyle("c", fontName="D", fontSize=9.5, leading=12.5)
CB = ParagraphStyle("cb", fontName="DB", fontSize=9.5, leading=12.5)

# (code, item, note)
DATA = [
 ("GENERALES", None, [
  ("Japón · estilo", [
   ("JP-01", "Patrón de olas seigaiha", "Mosaico repetible (tile), líneas finas."),
   ("JP-02", "Marco de sello hanko", "Cuadrado con borde irregular, sin texto adentro."),
   ("JP-03", "Arco de pasillo (hueco sin puerta)", "Arco alto de madera, estilo japonés, visto de frente."),
   ("JP-04", "Ramas de cerezo", "Horizontal, para bordes de pared."),
   ("JP-05", "Monte Fuji con nubes", "Panorámico ancho, estilo grabado ukiyo-e ORIGINAL (no copiar a Hokusai)."),
   ("JP-06", "Pagoda de cinco pisos", "Detallada, nada caricaturesca."),
   ("JP-07", "Abanico japonés (sensu)", ""),
   ("JP-08", "Linterna de papel (chōchin)", ""),
  ]),
  ("Guerra Fría · estilo", [
   ("CW-01", "Sello TOP SECRET", "Texto en sello de goma, bordes gastados."),
   ("CW-02", "Sello CLASSIFIED / DECLASSIFIED", "Dos versiones."),
   ("CW-03", "Barras de censura (texto tachado)", "Para fichas tipo expediente."),
   ("CW-04", "Águila con flechas y rama de olivo", "ORIGINAL. NO copiar el sello de la CIA, FBI ni el Gran Sello de EE. UU."),
   ("CW-05", "Hoz y martillo con estrella", ""),
   ("CW-06", "Osito soviético", "ORIGINAL. NO el Misha olímpico de 1980."),
   ("CW-07", "Teléfono rojo", "Teléfono antiguo de disco."),
   ("CW-08", "Botón rojo con la palabra DON'T", "Para el easter egg de Arkhipov."),
   ("CW-09", "Ladrillos del Muro de Berlín", "Trozo de muro con grietas."),
   ("CW-10", "Carpeta de expediente con clip", "Marco para fichas."),
   ("CW-11", "Símbolo del átomo", ""),
  ]),
  ("Comunes", [
   ("UI-01", "Televisor antiguo flotante con antenas", "Solo el marco; la pantalla vacía (transparente)."),
   ("UI-02", "Cinta de cine / rollo de película", "Para los cromitos de cine."),
   ("UI-03", "Cámara de cine antigua (estilo años 50)", ""),
  ]),
 ]),
 ("JAPÓN · HISTORIA", None, [
  ("Mutsuhito (Emperador Meiji)", [
   ("MUT-01", "Máscara Hannya", "ORIGINAL. NO calcar la imagen de VectorStock; inspirarse en el estilo grabado."),
   ("MUT-02", "Crisantemo imperial de 16 pétalos", "Emblema del emperador."),
   ("MUT-03", "Locomotora de vapor de 1872, de perfil", "Locomotora británica pequeña, chimenea alta. Realista."),
   ("MUT-04", "Torii del Meiji Shrine", "De madera sin pintar (NO rojo)."),
   ("MUT-05", "Katana rota", "Ley de 1876 que prohíbe las espadas."),
   ("MUT-06", "Pergamino del Charter Oath (1868)", "Rollo abierto con caligrafía."),
   ("MUT-07", "Puente Nijūbashi del Palacio Imperial", "Tokyo."),
   ("MUT-08", "Casco de samurái junto a un rifle", "Fin de los samuráis / ejército de conscriptos."),
   ("MUT-09", "Documento de la Constitución Meiji (1889)", ""),
   ("MUT-10", "Acorazado Mikasa", "Buque insignia de Tōgō en Tsushima, 1905."),
   ("MUT-11", "Calle de Tokyo de la era Meiji con faroles de gas", "Panorámico para pared."),
  ]),
  ("Ōkubo Toshimichi", [
   ("OKU-01", "Barco de vapor de la Misión Iwakura (1871)", ""),
   ("OKU-02", "Fábrica de seda de Tomioka (1872)", "Edificio de ladrillo."),
   ("OKU-03", "Sombrero de copa y levita", "Símbolo de la occidentalización."),
  ]),
  ("Itō Hirobumi", [
   ("ITO-01", "Libros de constituciones europeas y pluma", "Su viaje de estudio a Europa."),
   ("ITO-02", "Silla de primer ministro", "Primer primer ministro de Japón, 1885."),
   ("ITO-03", "Mapa de la península de Corea", "Residente general en Corea, 1905."),
  ]),
  ("Fukuzawa Yukichi", [
   ("FUK-01", "Libro abierto 'An Encouragement of Learning'", ""),
   ("FUK-02", "Edificio antiguo de la Universidad Keiō", ""),
   ("FUK-03", "Marco de billete genérico", "Fue el rostro del billete de 10.000 yenes (sin copiar el billete)."),
  ]),
  ("Yamagata Aritomo", [
   ("YAM-01", "Gorra militar y charreteras de la era Meiji", ""),
   ("YAM-02", "Rifle de la era Meiji", ""),
   ("YAM-03", "Pergamino del Rescripto a Soldados y Marineros (1882)", ""),
  ]),
  ("Yoshihito (Emperador Taishō)", [
   ("YOS-01", "Ornamento estilo 'Taishō Roman'", "Art nouveau japonés: lámpara o vitral."),
   ("YOS-02", "Biplano de la Primera Guerra Mundial", ""),
   ("YOS-03", "Reloj detenido a las 11:58", "Gran terremoto de Kantō, 1923."),
  ]),
  ("Tokugawa Yoshinobu", [
   ("TOK-01", "Emblema Tokugawa (tres hojas de malva, aoi)", ""),
   ("TOK-02", "Castillo Nijō", "Donde devolvió el poder en 1867."),
   ("TOK-03", "Cámara fotográfica antigua de fuelle", "En su retiro fue fotógrafo aficionado."),
   ("TOK-04", "Bicicleta antigua", "También le encantaba la bicicleta."),
  ]),
  ("Saigō Takamori", [
   ("SAI-01", "Perro japonés (como el de su estatua en Ueno)", ""),
   ("SAI-02", "Armadura de samurái", ""),
   ("SAI-03", "Colina de Shiroyama", "Su última batalla, 1877."),
  ]),
 ]),
 ("JAPÓN · CROMITOS ESPECIALES", None, [
  ("Akira Kurosawa", [
   ("KUR-01", "Portal en ruinas bajo la lluvia", "Inspirado en Rashomon, sin copiar escenas."),
   ("KUR-02", "Silla de director y megáfono", ""),
   ("KUR-03", "Siete katanas clavadas en el suelo", "Guiño a Seven Samurai."),
  ]),
  ("Toshirō Mifune", [
   ("MIF-01", "Silueta de rōnin con katana al hombro", "Genérico, no copiar fotogramas."),
   ("MIF-02", "Sombrero de paja de rōnin", ""),
  ]),
  ("Masaki Kobayashi", [
   ("KOB-01", "Armadura de samurái vacía sobre un soporte", "Guiño a Harakiri."),
   ("KOB-02", "Biwa (laúd japonés)", "Guiño a Kwaidan."),
   ("KOB-03", "Linterna fantasma", ""),
  ]),
  ("Ryūnosuke Akutagawa", [
   ("AKU-01", "Puerta Rashōmon", ""),
   ("AKU-02", "Hilo de araña sobre una flor de loto", "The Spider's Thread."),
   ("AKU-03", "Kappa", "Su novela Kappa."),
   ("AKU-04", "Bosque de bambú oscuro", "In a Grove."),
   ("AKU-05", "Monje budista de perfil con nariz larga", "The Nose. Estilo grabado, no caricatura."),
  ]),
  ("Yukio Mishima", [
   ("MIS-01", "Katana con su vaina", ""),
   ("MIS-02", "Pabellón Dorado (Kinkaku-ji)", "Su novela."),
   ("MIS-03", "Olas del mar", "The Sound of Waves."),
  ]),
  ("Jun'ichirō Tanizaki", [
   ("TAN-01", "Cuenco de laca a la luz de una vela", "In Praise of Shadows."),
   ("TAN-02", "Shōji (biombo de papel) con sombras", ""),
   ("TAN-03", "Gato", "A Cat, a Man and Two Women."),
  ]),
  ("Yasunari Kawabata", [
   ("KAW-01", "Tren saliendo de un túnel a la nieve", "Snow Country."),
   ("KAW-02", "Grulla de origami", "Thousand Cranes."),
   ("KAW-03", "Medalla genérica", "Premio Nobel 1968 (no copiar el diseño oficial)."),
  ]),
  ("Studio Ghibli", [
   ("GHI-01", "Mitsubishi A6M Zero realista, de perfil", "Muy detallado, tributo. The Wind Rises."),
   ("GHI-02", "Mitsubishi A6M Zero en vista 3/4, volando", "Para el easter egg flotante."),
   ("GHI-03", "Cuaderno de bocetos y lápiz", "Miyazaki dibuja a mano."),
   ("GHI-04", "Nubes en el cielo", ""),
  ]),
 ]),
 ("GUERRA FRÍA · ESTADOS UNIDOS", None, [
  ("Harry Truman", [
   ("TRU-01", "Placa de escritorio 'The Buck Stops Here'", ""),
   ("TRU-02", "Avión C-47 del puente aéreo de Berlín", ""),
   ("TRU-03", "Cajas de ayuda del Plan Marshall", ""),
  ]),
  ("Dwight Eisenhower", [
   ("EIS-01", "Esfera de pentágonos de la Luna 2", "Regalo de Khrushchev, 1959."),
   ("EIS-02", "Adorno de Navidad con Sputnik aterrizando en una luna", "Otro regalo de Khrushchev."),
   ("EIS-03", "Avión espía U-2", ""),
   ("EIS-04", "Palo de golf", ""),
  ]),
  ("John F. Kennedy", [
   ("KEN-01", "Misiles en Cuba", ""),
   ("KEN-02", "Cohete rumbo a la Luna", ""),
   ("KEN-03", "Lancha PT-109", ""),
   ("KEN-04", "Texto 'Ich bin ein Berliner'", "Estilo cartel."),
   ("KEN-05", "Mecedora", "Easter egg: la usaba por su dolor de espalda."),
   ("KEN-06", "Fotografía aérea de una base de misiles (estilo U-2)", "Para la tarjeta de la crisis de los misiles."),
  ]),
  ("Lyndon B. Johnson", [
   ("JOH-01", "Helicóptero Huey de Vietnam", ""),
   ("JOH-02", "Sombrero de vaquero texano", ""),
   ("JOH-03", "Plumas de firma de ley", "Ley de Derechos Civiles, 1964."),
  ]),
  ("Richard Nixon", [
   ("NIX-01", "Grabadora de cinta (Watergate)", ""),
   ("NIX-02", "Paleta de ping-pong", "Diplomacia del ping-pong con China."),
   ("NIX-03", "Huella en la Luna", "Apolo 11, 1969."),
  ]),
  ("Gerald Ford", [
   ("FOR-01", "Botón con la palabra WIN", "Whip Inflation Now."),
   ("FOR-02", "Helicóptero en la azotea", "Caída de Saigón, 1975."),
  ]),
  ("Jimmy Carter", [
   ("CAR-01", "Maní", ""),
   ("CAR-02", "Antorcha olímpica genérica", "Boicot de 1980 (sin aros olímpicos)."),
   ("CAR-03", "Dos manos estrechándose", "Acuerdos de Camp David."),
  ]),
  ("Ronald Reagan", [
   ("REA-01", "Cajas de armas", "Irán-Contra."),
   ("REA-02", "Satélite con láser", "Iniciativa 'Star Wars' (SDI)."),
   ("REA-03", "Frasco de gomitas (jelly beans)", ""),
  ]),
  ("George H. W. Bush", [
   ("BUS-01", "Tanque en el desierto", "Guerra del Golfo, 1991."),
   ("BUS-02", "Bandera soviética bajando de un mástil", "Fin de la URSS, 1991."),
  ]),
 ]),
 ("GUERRA FRÍA · URSS Y ALIADOS", None, [
  ("Iósif Stalin", [
   ("STA-01", "Pipa", ""),
   ("STA-02", "Tractor de los Planes Quinquenales", ""),
   ("STA-03", "Torre de vigilancia con alambre de púas", "Gulag."),
  ]),
  ("Nikita Khrushchev", [
   ("KHR-01", "Zapato sobre un podio", "Sin el emblema oficial de la ONU; solo 'UN' en texto."),
   ("KHR-02", "Mazorca de maíz", ""),
   ("KHR-03", "Satélite Sputnik", ""),
  ]),
  ("Leonid Brezhnev", [
   ("BRE-01", "Pecho con muchas medallas", ""),
   ("BRE-02", "Tanque en Praga, 1968", ""),
   ("BRE-03", "Auto Lada", ""),
  ]),
  ("Yuri Andropov", [
   ("AND-01", "Escudo y espada", "ORIGINAL, NO el emblema oficial de la KGB."),
   ("AND-02", "Pantalla de alerta de misiles", "Incidente de Petrov, 1983."),
  ]),
  ("Konstantin Chernenko (si entra)", [
   ("CHE-01", "Antorcha olímpica genérica", "Boicot de 1984."),
  ]),
  ("Mijaíl Gorbachov", [
   ("GOR-01", "El Muro de Berlín cayendo", ""),
   ("GOR-02", "Periódico abierto", "Glasnost."),
   ("GOR-03", "Reactor nuclear", "Chernóbil, 1986."),
  ]),
  ("Fidel Castro", [
   ("FID-01", "Misiles", ""),
   ("FID-02", "Puro (habano)", ""),
   ("FID-03", "Gorra militar verde olivo", ""),
   ("FID-04", "Yate Granma", "1956."),
  ]),
 ]),
]

def build(path):
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=16*mm, bottomMargin=16*mm,
                            title="88 Virtual Reality - Lista de vectoriales")
    s = []
    s.append(Paragraph("88 Virtual Reality · Lista de vectoriales", H1))
    s.append(Paragraph("Para: Gemini · De: Claude (programación)", B))
    s.append(Spacer(1, 8))
    s.append(Paragraph("Reglas de estilo (para todos)", H2))
    rules = [
        "Línea blanca (#FFFFFF) sobre fondo TRANSPARENTE. Sin rellenos de color.",
        "Estilo grabado (engraving): sombreado con líneas, realista, NADA infantil ni caricaturesco.",
        "Mismo grosor de línea en todos para que se vean como una sola familia.",
        "Formato: SVG ideal. Si no, PNG de 2000 px con fondo transparente.",
        "Un archivo por ítem, nombrado con su código. Ejemplo: MUT-03_locomotora.svg",
        "Todo ORIGINAL: no calcar fotos, películas, logos ni sellos oficiales.",
        "Nada de personas reales: las fotos de los personajes las pone el profesor.",
    ]
    for r in rules:
        s.append(Paragraph("• " + r, B))
    s.append(Spacer(1, 4))
    s.append(Paragraph("Entrega: los archivos sueltos o en un ZIP (no pegados en un PDF), así no pierden la transparencia.", B))

    for sec, _, groups in DATA:
        s.append(Paragraph(sec, H2))
        for name, rows in groups:
            t = [[Paragraph("Código", CB), Paragraph("Vectorial", CB), Paragraph("Nota", CB)]]
            t += [[Paragraph(c, C), Paragraph(i, C), Paragraph(n, C)] for c, i, n in rows]
            tbl = Table(t, colWidths=[22*mm, 72*mm, 80*mm], repeatRows=1)
            tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f1ece0")),
                ("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#d8d2c4")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ]))
            s.append(KeepTogether([Paragraph(name, H3), tbl]))
    total = sum(len(r) for _, _, g in DATA for _, r in g)
    s.append(Spacer(1, 10))
    s.append(Paragraph(f"Total: {total} vectoriales.", ParagraphStyle("t", parent=B, fontName="DB")))
    doc.build(s)
    return total

print(build("/home/claude/88vr/88VR_lista_vectoriales.pdf"))
