# Prompts para darle trabajo a Claude (y a tus agentes)

Un buen encargo tiene **4 partes**. Si falta una, Claude la adivina.

| Parte | Qué dice | Ejemplo |
|---|---|---|
| **Contexto** | Quién eres, qué evento, para quién | «Organizo un festival gratuito de IA para creadores en Lima, el 12 de diciembre» |
| **Tarea** | Qué tiene que hacer, con verbos | «Busca, propón, arma, redacta» |
| **Entrega** | Qué te devuelve y en qué formato | «Una tabla», «5 versiones», «la web publicada» |
| **Reglas** | Lo que no puede hacer o debe cuidar | «Nada se envía sin mi OK», «sin datos personales» |

## Prompts reales que usamos

**Armar el equipo**
```
Arma un equipo de agentes para hacer un spot vertical de mi marca. Yo solo hablo con el supervisor. El supervisor reparte el trabajo y revisa todo contra el brand book y el guion; un agente de prompts escribe el encargo de cada agente; el agente de branding junta referencias y arma la hoja de estilos; el agente de voz graba el guion con ElevenLabs; y el agente de animaciones arma las escenas en código. Nada se entrega sin el OK del supervisor.
```

**Explorar un estilo**
```
Explora estos afiches y letreros chicha que te paso y lo que ya tenemos en la landing. Fíjate en las letras, los colores flúor y cómo arman cada afiche. Con eso define el estilo del spot: qué va en cada escena y qué no. Que no se vea copiado; sé autocrítico.
```

## Prompts para copiar, con las 4 partes

Cada agente de [`agentes/`](../agentes/) tiene el suyo. Algunos:

**La web**
```
Contexto: organizo [evento], el [fecha], en [sede]. El manual de marca está en marca/manual.md.
Tarea: haz la web: qué es, cuándo, quiénes hablan y un registro de 4 datos. Que cargue rápido en el celular y tenga buen SEO.
Entrega: la web versionada en git y publicada en Cloudflare, con confirmación por correo.
Reglas: manda el evento «registro» a Meta, TikTok y Analytics sin correos ni teléfonos. Cada enlace de redes lleva su UTM.
```

**Los anuncios**
```
Contexto: evento [evento]; público [público]; presupuesto de pauta [monto].
Tarea: con el conector de Meta, busca en la Biblioteca de anuncios los de [tema] que llevan más meses activos y dime qué gancho usan. Haz 5 versiones para mi evento.
Entrega: las 5 piezas con su texto y su enlace UTM, subidas EN PAUSA.
Reglas: no actives nada ni cambies presupuestos sin mi OK.
```

**El merch**
```
Contexto: evento [evento]; manual de marca en marca/manual.md.
Tarea: diseña 8 stickers con la marca y arma una ficha por pieza (medida, cantidad, material). Busca talleres de [ciudad] en TikTok y Google y redacta un mensaje corto para cotizar con la imagen.
Entrega: diseños, fichas, lista de talleres y el mensaje.
Reglas: no envíes nada sin mi OK.
```

**Un video**
```
Contexto: mascota [descripción y referencia]; canción [canción]; manual de marca en marca/manual.md.
Tarea: mide el ritmo de la canción y marca el coro. Arma un storyboard con una imagen clave por toma. Con las escenas aprobadas, anima al ritmo exacto y monta el reel con voz.
Entrega: primero el storyboard; con mi OK, el video.
Reglas: no animes nada sin aprobar las escenas; nada tapado por los botones de Reels.
```

## Tips

- **Pídele que pregunte.** «Si te falta un dato, pregúntame antes de inventarlo.»
- **Pídele que sea autocrítico.** «Revisa tu entrega como la vería el público antes de mostrármela.»
- **Que deje todo escrito.** «Actualiza el plan con lo que aprobé y lo que descartamos, con la fecha.»
