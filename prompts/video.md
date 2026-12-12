# Cómo hacer un video con IA

**En este orden: guion → escenas → tomas → edición.** Cambiar un guion es gratis; rehacer un video ya generado cuesta tiempo y créditos.

| Paso | Qué haces | Herramientas |
|---|---|---|
| 1 · Guion | Escribes lo que se dice, **como suena** | Claude, ChatGPT |
| 2 · Escenas | Una imagen clave por escena (storyboard). Se aprueban antes de animar | ChatGPT, Nano Banana |
| 3 · Tomas | Animas cada escena: con IA de video o con código | Veo, Kling, Seedance, Higgsfield · Remotion, HyperFrames |
| 4 · Edición | Juntas tomas, voz, música y textos, y revisas cuadro por cuadro | Remotion, CapCut, ffmpeg, ElevenLabs |

## 1 · Guion

Prompt real:

```
Escribe un guion de 40 segundos como locutor de radio que anuncia un concierto chicha. Que arranque con «¡Atención, atención, Perú!», diga qué es el festival, qué vas a aprender y la fecha. Nada de jerga rara. Grábalo en ElevenLabs con una voz de locutor peruano.
```

El truco: escríbelo **como suena**, para que la voz lo lea bien (siglas y nombres en inglés, a la peruana):

```
[excited] ¡Atención, atención, Perú! ¡Llega el Ei Ai Cóntent Fest: el festival para aprender a crear contenido con inteligencia artificial! ¡Aprende en persona, junto a expertos, a crear videos e imágenes con i-a! ¡Este sábado doce de diciembre! ¡Regístrate y no te lo pierdas!
```

Ajustes que usamos en ElevenLabs: Eleven v4 · stability 0.5 · speed 1.0.

## 2 · Escenas (una imagen por escena)

Para cada escena: **ESCENA** (qué pasa y cómo es el plano) · **ESTILO** · **PERSONAJES** (con su referencia) · **LUGAR** · **LO QUE NO VA** · **REFERENCIA DE ENCUADRE**.

Prompt real (una escena del video de Clawd, nuestra mascota en pixel art):

```
SCENE: Close-up, side profile: the lead singer Clawd sings into a microphone held by its right side stub, deep blue backlight and haze behind, a microphone stand in the foreground.
STYLE: 16-bit pixel art, crisp hard-edged square pixels, no anti-aliasing, no blur, limited palette (about 32 colors), 16:9 frame, one frame from a cinematic pixel-art music video.
CHARACTERS: every character is "Clawd", exactly as in the FIRST attached image (pixel-art sprite sheet): a cute orange rectangular creature, two small black vertical rectangle eyes, NO mouth, no clothes.
ANATOMY RULE (very important, check every character before finishing): each Clawd has EXACTLY TWO arms (one side stub on each side) and EXACTLY FOUR short legs. Never add extra arms.
SETTING: a grand theater stage at night: tall blue curtains lit from behind, blue haze and light beams, dark stage floor with reflections.
DO NOT draw any text, letters, numbers or logos. Do not draw humans.
COMPOSITION REFERENCE: use the SECOND attached image only for camera framing, angle, lens and lighting. Do not copy faces or people.
```

Fíjate en la **regla de anatomía**: si un personaje sale mal seguido (brazos de más, por ejemplo), escribe la regla en mayúsculas y pide que la revise antes de terminar.

## 3 · Tomas

Prompt real (animar con código):

```
Anima el guion con el estilo que definió branding: una escena por frase y que cada palabra aparezca justo cuando el locutor la dice. Las fotos en blanco y negro con un poco de movimiento propio. Nada que vibre todo el tiempo; los golpes, solo con la música.
```

Con una IA de video (Veo, Kling, Seedance), sube la imagen de la escena aprobada y describe solo el movimiento:

```
[Escena aprobada adjunta] 5 seconds. Slow dolly-in towards the singer; the haze drifts; the light beams pulse on the beat. Keep the pixel-art style and the exact characters. No new characters, no text.
```

## 4 · Edición y revisión

Prompt real:

```
Revisa el video cuadro por cuadro antes de mostrármelo: que nada quede tapado por los botones de Reels, que no se corte ningún texto y que todo se vea de nuestra marca. Si algo falla, devuélveselo al agente que corresponde.
```

## Tips

1. **Una idea por toma.** Si pasan dos cosas, son dos tomas.
2. **Imagen antes que video.** Aprueba el cuadro clave y recién anima: ahorras créditos.
3. **Di la duración y el movimiento:** «5 segundos, cámara lenta hacia adelante».
4. **Prueba en corto.** Genera 5 segundos; si funciona, alargas.
5. **Mide el ritmo.** Si hay música, saca los golpes por minuto (BPM) y corta en el golpe.
