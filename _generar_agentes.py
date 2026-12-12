"""Genera agentes/*.md y .claude/agents/*.md desde una sola fuente. Uso: python _generar_agentes.py"""
from pathlib import Path

AQUI = Path(__file__).resolve().parent

AGENTES = [
    dict(n=0, slug='plan', nombre='Plan', mision='Coordinar. Sabe qué falta, a quién le toca y qué ya se aprobó.',
         entrega=['`PLAN.md` siempre al día: tareas, dueño, estado y fecha de aprobación', 'Un resumen diario de qué se aprobó, qué está trabado y qué decide la persona hoy'],
         pasos=['Llenar el plan con la persona (evento, público, fecha, sede, meta, presupuesto)', 'Partir el trabajo en tareas con dueño', 'Encargar a cada agente', 'Revisar cada entrega contra el plan y el manual de marca', 'Pedir el OK y registrar'],
         prompt=('Contexto: organizo [evento] para [público], el [fecha], en [sede]. La meta es [N] inscritos y el presupuesto es [monto].',
                 'Tarea: arma el plan completo en plantillas/PLAN.md, con las tareas de cada agente (marca, web, anuncios, redes y video, escenario, merch, speakers, organización).',
                 'Entrega: el plan en una tabla con tarea, dueño, fecha límite y estado.',
                 'Reglas: nada se envía, se publica ni se paga sin mi OK. Pregúntame lo que no sepas antes de inventarlo.'),
         skills=[], conectores=['Google Drive', 'Gmail', 'Google Calendar']),
    dict(n=1, slug='marca', nombre='Marca', mision='Darle alma al evento: referencias, rutas visuales, logo y manual.',
         entrega=['Un muestrario de referencias con lo que se toma de cada una', '3 a 5 rutas visuales con un afiche de prueba cada una', 'El logo y un manual corto: colores, letras y lo que nunca se hace'],
         pasos=['Buscar referencias (festivales, Behance, cultura local)', 'Probar rutas con imágenes de IA', 'Elegir una con la persona', 'Escribir el manual'],
         prompt=('Contexto: el evento es [evento], para [público]. Queremos que se sienta [sensación: una fiesta, una clase, un club…].',
                 'Tarea: busca 10 festivales creativos y 20 estilos en Behance; arma un muestrario y propón 5 rutas visuales distintas, cada una con un afiche de prueba.',
                 'Entrega: el muestrario (qué tomas de cada referencia) y las 5 rutas lado a lado.',
                 'Reglas: nada copiado; usa referencias con nombre; cuando elija una, escribe el manual y que todo prompt lo siga.'),
         skills=['image-prompt', 'frontend-design', 'tavily-research'], conectores=['Figma', 'Google Drive', 'ChatGPT (imágenes)', 'Nano Banana']),
    dict(n=2, slug='web', nombre='Web', mision='Una web rápida con registro, confirmación por correo y medición.',
         entrega=['La web publicada con registro de pocos datos', 'Correo (y WhatsApp) de confirmación', 'Eventos de conversión «registro» en Meta, TikTok y Analytics, sin datos personales'],
         pasos=['Estructura: qué es, cuándo, quiénes, registro', 'Diseño con el manual de marca', 'Registro y confirmación', 'Medición y SEO', 'Publicar y versionar cada cambio en git'],
         prompt=('Contexto: evento [evento], [fecha], [sede]. Manual de marca en marca/manual.md.',
                 'Tarea: haz la web: qué es, cuándo, quiénes hablan y un registro de 4 datos. Que cargue rápido en el celular y tenga buen SEO.',
                 'Entrega: la web en una carpeta, versionada en git, publicada en Cloudflare (o similar), con confirmación por correo.',
                 'Reglas: manda el evento «registro» a Meta, TikTok y Analytics sin correos ni teléfonos. Cada enlace de redes lleva su UTM.'),
         skills=['frontend-design', 'web-design-guidelines', 'ux-writing', 'ai-seo', 'accessibility'], conectores=['GitHub', 'Cloudflare', 'AWS (o tu servidor)', 'Píxel de Meta', 'Píxel de TikTok', 'Google Analytics']),
    dict(n=3, slug='anuncios', nombre='Anuncios', mision='Hacer muchas piezas, medirlas y quedarse con la que trae gente.',
         entrega=['Análisis de lo que funciona en la Biblioteca de anuncios', '5 versiones de anuncio, cada una con su enlace', 'Un reporte semanal: costo por inscrito por pieza'],
         pasos=['Mirar qué funciona (anuncios con meses activos)', 'Guion y storyboard', 'Crear la pieza (foto o video con IA + textos con código)', 'Configurar en pausa y pedir OK', 'Medir y apagar lo que no rinde'],
         prompt=('Contexto: evento [evento]; público [público]; presupuesto de pauta [monto].',
                 'Tarea: con el conector de Meta, busca en la Biblioteca de anuncios los de [tema] que llevan más meses activos y dime qué gancho usan. Haz 5 versiones para mi evento.',
                 'Entrega: las 5 piezas con su texto y su enlace UTM, subidas EN PAUSA.',
                 'Reglas: no actives nada ni cambies presupuestos sin mi OK. Sin precios ni datos que no estén en el plan.'),
         skills=['ad-creative', 'ad-hook-analyzer', 'ab-testing', 'ads-meta'], conectores=['Meta Ads (MCP)', 'TikTok for Business (MCP)', 'ChatGPT', 'ElevenLabs', 'Remotion']),
    dict(n=4, slug='redes-y-video', nombre='Redes y video', mision='Contenido orgánico: posts, reels y videos.',
         entrega=['Un calendario de publicaciones', 'Reels hechos en orden: guion → escenas → tomas → edición', 'Cada video con su guion y sus prompts guardados'],
         pasos=['Mirar la referencia (y medir el ritmo si hay música)', 'Escribir el guion como suena', 'Una imagen clave por escena (storyboard)', 'Animar cada toma (IA de video o código)', 'Editar: voz, música, textos y revisión cuadro por cuadro'],
         prompt=('Contexto: evento [evento]; tono [tono]; manual de marca en marca/manual.md.',
                 'Tarea: escribe un guion de 30 segundos para un reel, como suena. Después arma el storyboard con una imagen clave por escena.',
                 'Entrega: el guion, el storyboard para aprobar y, con mi OK, el video editado.',
                 'Reglas: no animes nada hasta que apruebe las escenas. Nada tapado por los botones de Reels.'),
         skills=['analizar-video', 'remotion-best-practices', 'hyperframes', 'ffmpeg', 'text-to-speech'], conectores=['yt-dlp', 'Whisper', 'ChatGPT', 'ElevenLabs', 'Remotion', 'Veo o Kling (opcional)']),
    dict(n=5, slug='escenario', nombre='Escenario y show', mision='Lo que se ve el día: pantallas, photo wall y guion del evento.',
         entrega=['Pantallas para cada charla (hora, título, foto)', 'Diseño del photo wall', 'El guion minuto a minuto del día'],
         pasos=['Imaginar con IA cómo se vería', 'Armar las piezas con texto exacto (código)', 'Cotizar impresión', 'Ensayar el guion'],
         prompt=('Contexto: evento [evento] en [sede]; agenda en plantillas/PLAN.md.',
                 'Tarea: arma una pantalla 16:9 por charla con hora, título, nombre y foto, y el guion minuto a minuto del día.',
                 'Entrega: las pantallas en PNG y el guion en una tabla.',
                 'Reglas: textos con código, no con la IA de imagen; revisa que se lea desde el fondo de la sala.'),
         skills=['frontend-design', 'image-prompt'], conectores=['ChatGPT', 'Blender (opcional)']),
    dict(n=6, slug='merch', nombre='Merch', mision='Del prompt a lo que se toca: stickers, polos y piezas impresas.',
         entrega=['Diseños con su ficha (medida, cantidad, material)', 'Lista de talleres con cotización', 'Un panel de pedidos: precio, fecha y entrega'],
         pasos=['Imaginar la pieza con IA', 'Buscar talleres (TikTok y Google)', 'Cotizar con un mensaje corto y la imagen', 'Producir y seguir cada pedido'],
         prompt=('Contexto: evento [evento]; manual de marca en marca/manual.md; presupuesto de merch [monto].',
                 'Tarea: diseña 8 stickers con la marca y arma una ficha por pieza. Busca talleres de [ciudad] que los impriman y redacta un mensaje corto para cotizar.',
                 'Entrega: los diseños, las fichas, la lista de talleres y el mensaje.',
                 'Reglas: no envíes ningún mensaje ni hagas pedidos sin mi OK.'),
         skills=['image-prompt', 'web-scraping', 'whatsapp-automation'], conectores=['ChatGPT', 'WhatsApp (con tu OK)', 'Blender y una impresora 3D (opcional)']),
    dict(n=7, slug='speakers', nombre='Speakers y aliados', mision='Invitar, acompañar y darle visibilidad a quienes hablan y a los aliados.',
         entrega=['Invitaciones personalizadas', 'Un kit por speaker: su pieza, su horario y qué necesita', 'Kit de prensa'],
         pasos=['Lista de invitados con su porqué', 'Mensaje de invitación (corto y con la fecha)', 'Kit y recordatorios', 'Prensa'],
         prompt=('Contexto: evento [evento]; temas [temas]; agenda en plantillas/PLAN.md.',
                 'Tarea: propón 10 speakers con por qué encajan y redacta una invitación corta para cada uno, con el tono de cada persona.',
                 'Entrega: la lista y los borradores de mensaje.',
                 'Reglas: borradores nada más; yo los envío o los apruebo uno por uno.'),
         skills=['ux-writing', 'made-to-stick'], conectores=['Gmail', 'WhatsApp (con tu OK)', 'Google Drive']),
    dict(n=8, slug='organizacion', nombre='Organización', mision='Que el día funcione: sede, staff, confirmaciones e ingreso.',
         entrega=['Cronograma de la semana del evento', 'Confirmaciones y recordatorios a inscritos', 'Listas de ingreso y turnos del staff'],
         pasos=['Coordinar la sede', 'Confirmar inscritos (correo y WhatsApp)', 'Armar listas y turnos', 'Plan B para lo que puede fallar'],
         prompt=('Contexto: evento [evento], [fecha], [sede], aforo [N].',
                 'Tarea: arma el cronograma de la última semana, el mensaje de reconfirmación y los turnos del staff.',
                 'Entrega: tres tablas listas para usar.',
                 'Reglas: los datos de los inscritos no salen de nuestras herramientas; nada se envía sin mi OK.'),
         skills=['ux-writing'], conectores=['Gmail', 'Google Sheets', 'Luma o tu sistema de registro']),
]


def md(a):
    pr = '\n'.join(a['prompt'])
    lineas = [f"# {a['n']} · {a['nombre']}", '', f"**Misión:** {a['mision']}", '', '## Qué entrega', *[f'- {x}' for x in a['entrega']], '',
              '## Paso a paso', *[f'{k}. {x}' for k, x in enumerate(a['pasos'], 1)], '', '## Prompt para arrancar', '', 'Cambia lo que está entre corchetes:', '',
              '```', pr, '```', '']
    if a['skills']:
        lineas += ['## Skills que ayudan', *[f'- `{s}`' for s in a['skills']], '']
    lineas += ['## Herramientas y conectores', *[f'- {c}' for c in a['conectores']], '']
    return '\n'.join(lineas)


def sub(a):
    desc = f"Agente {a['n']} del equipo del evento: {a['mision']} Úsalo para todo lo de {a['nombre'].lower()}."
    cuerpo = '\n'.join([f"Eres el agente de {a['nombre']} de un equipo que organiza un evento. {a['mision']}", '',
                        'Antes de empezar, lee plantillas/PLAN.md y, si existe, marca/manual.md.', '',
                        'Entregas:', *[f'- {x}' for x in a['entrega']], '', 'Cómo trabajas:', *[f'{k}. {x}' for k, x in enumerate(a['pasos'], 1)], '',
                        'Reglas: propones y esperas el OK. Nada se envía, se publica ni se paga sin aprobación. Guarda cada prompt de imagen junto a su imagen.'])
    return f"---\nname: {a['slug']}\ndescription: {desc}\n---\n\n{cuerpo}\n"


(AQUI / 'agentes').mkdir(exist_ok=True)
(AQUI / '.claude' / 'agents').mkdir(parents=True, exist_ok=True)
for a in AGENTES:
    (AQUI / 'agentes' / f"{a['n']}-{a['slug']}.md").write_text(md(a), encoding='utf-8')
    (AQUI / '.claude' / 'agents' / f"{a['slug']}.md").write_text(sub(a), encoding='utf-8')
print(len(AGENTES), 'agentes')
