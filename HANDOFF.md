# HANDOFF · organiza-tu-evento-con-ia (14-dic-2026)

Repo **público** (CC BY 4.0): https://github.com/tamibot/organiza-tu-evento-con-ia
Se creó el 11-dic para la lámina 15 («Llévate todo esto») de la bienvenida del AI Content Fest 2026, por pedido de Martín: «un repo organiza un evento con todo lo aprendido (agentes, skills)». El QR del deck apunta acá. Lo mantiene la sesión «AICF 9 · Presentación MVO»; el estado del deck está en `ai-content-fest-2026/handoff/sesiones/presentacion-mvo.md`.

## Estado

Publicado y completo. Sin cambios después del evento. Se revisó con grep que no tuviera datos privados (correos, teléfonos, RUC, DNI, claves, IDs de cuentas de anuncios): limpio.

## Qué hay

| Ruta | Qué es |
|---|---|
| `README.md` | Para quién es, cómo empezar en 3 pasos y el mapa del repo |
| `CLAUDE.md` | Instrucciones para que Claude trabaje como «el Plan» |
| `agentes/0-plan.md` … `8-organizacion.md` | Un agente por área, con su prompt de arranque en 4 partes (Contexto / Tarea / Entrega / Reglas), skills y conectores |
| `.claude/agents/*.md` | Los mismos agentes como subagentes de Claude Code |
| `_generar_agentes.py` | **Fuente de los dos anteriores.** Se edita acá y se corre `python _generar_agentes.py`; no se editan los .md a mano |
| `prompts/imagen.md`, `video.md`, `para-claude.md` | Cómo escribir prompts (imagen en 9 partes; video: guion → escenas → tomas → edición) |
| `guias/herramientas-y-formas.md` | Tipos de herramientas de IA y las tres formas de crear (generado / código / combinado), con cómo se paga cada una |
| `guias/skills-y-conectores.md` | Skills y conectores recomendados por área |
| `plantillas/PLAN.md`, `otras-plantillas.md` | Plantilla del plan del evento y otras cortas (brief de marca, guion de video, mensaje para cotizar, cronograma de las últimas 4 semanas) |

## Decisiones

- 11-dic: el archivo de prompts para Claude se llama `prompts/para-claude.md` y no `claude.md`: en Windows chocaba con `CLAUDE.md` (no distingue mayúsculas).
- 11-dic: licencia CC BY 4.0; todo genérico, sin datos del AICF ni de proveedores, speakers o inscritos.
- 12-dic: los anexos de prompts completos salieron del deck; las láminas remiten a este repo.

## Pendientes (opcionales, nadie los pidió como obligatorios)

1. Revisar qué skills de `guias/skills-y-conectores.md` y de los agentes son públicos (instalables por cualquiera) y marcar los propios de esta máquina. Probable propio: `analizar-video`. Verificar los demás con la skill `find-skills` antes de marcarlos.
2. Probar el QR del deck con un celular.

## Credenciales

Ninguna. El repo no usa ni guarda claves.
