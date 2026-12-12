# Organiza tu evento con IA

Todo lo que aprendimos organizando el **AI Content Fest 2026** (Lima, 12 de diciembre): una persona y un equipo de agentes de IA hicieron la marca, la web, los anuncios, los videos, el merch y la organización de un festival con más de 3 000 inscritos.

Aquí está el método completo, listo para copiar: los agentes, sus prompts, los skills que usamos, las guías para escribir buenos prompts de imagen y video, y las plantillas.

> No hace falta saber programar. Necesitas [Claude Code](https://claude.com/claude-code) (o cualquier asistente de IA) y ganas de crear.

## Cómo usarlo en 3 pasos

1. **Descarga este repositorio**: botón verde **Code → Download ZIP**, o `git clone`.
2. **Ábrelo con Claude Code** dentro de la carpeta (`claude` en la terminal, o la app de escritorio).
3. **Dile:**
   ```
   Lee CLAUDE.md y ayúdame a organizar mi evento. Empieza llenando plantillas/PLAN.md conmigo:
   qué evento es, para quién, cuándo, dónde y cuál es la meta de inscritos.
   ```

Claude va a trabajar como **el Plan** (el agente que coordina) y va a repartir el trabajo entre los agentes de `agentes/`. Tú solo apruebas.

## Qué hay adentro

| Carpeta | Qué tiene |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | Las reglas del equipo: cómo trabaja el Plan y qué nunca se hace sin tu OK |
| [`agentes/`](agentes/) | Un archivo por agente: qué hace, qué entrega, su prompt para arrancar, sus skills y conectores |
| [`.claude/agents/`](.claude/agents/) | Los mismos agentes como subagentes de Claude Code, listos para usar |
| [`prompts/`](prompts/) | Cómo escribir buenos prompts de imagen, de video y para Claude, con ejemplos reales |
| [`guias/`](guias/) | Las herramientas de IA, las tres formas de crear (generado, código, combinado) y los skills |
| [`plantillas/`](plantillas/) | El plan, el brief de marca, el guion de video, el mensaje para cotizar y el cronograma |

## El equipo

| # | Agente | Qué hace |
|---|---|---|
| 0 | **Plan** | Sabe qué falta, a quién le toca y qué ya se aprobó |
| 1 | **Marca** | Referencias, rutas visuales, logo y manual |
| 2 | **Web** | Página, registro, correos y medición |
| 3 | **Anuncios** | Piezas, pauta en Meta y TikTok, y qué funciona |
| 4 | **Redes y video** | Posts, reels y videos con guion, escenas, tomas y edición |
| 5 | **Escenario y show** | Pantallas, photo wall y guion del día |
| 6 | **Merch** | Stickers, polos y piezas impresas: diseño, talleres y pedidos |
| 7 | **Speakers y aliados** | Invitaciones, kits y prensa |
| 8 | **Organización** | Sede, logística, staff, confirmaciones y el día |

**La regla de oro:** el agente propone → tú apruebas → se hace → se mide. Nada se envía, se publica ni se paga sin tu OK.

## Licencia

Contenido bajo [CC BY 4.0](LICENSE): úsalo, cámbialo y compártelo citando al AI Content Fest.

Hecho con cariño desde Perú. **Creado para quienes crean.**
