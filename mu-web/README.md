# Mu en la web, con clave compartida

"Pregúntale a Mu" en una dirección de internet propia (por ejemplo `https://mu-cerebro.fly.dev`). Quien tenga la
clave entra desde cualquier navegador, sin cuenta de Claude. Usa el mismo servidor que el Raspberry Pi
(`mu-pi/servidor.py`): con `MU_CLAVE_ACCESO` definida, pide la clave y limita el uso.

## Cómo funciona

- **Entrada:** una pantalla pide la clave una vez por navegador y deja una cookie firmada por 30 días. Sin cookie no se
  ve la página, el cerebro ni los registros.
- **Clave de la API:** vive como secreto en el servidor. El navegador nunca la ve.
- **Límites:** 60 llamadas al modelo por hora y por navegador (una pregunta usa 3 o 4) y 400 por día entre todos. Se
  cambian en `fly.toml` (`MU_LIMITE_HORA`, `MU_LIMITE_DIA`).
- **Intentos fallidos:** tras 10 claves erradas desde una misma IP, se bloquea 15 minutos.
- **Cambiar la clave** cierra todas las sesiones abiertas: es la forma de sacar a alguien.
- **Registros:** consultas, temas y "¿Te sirvió?" se guardan en un disco del servidor (`/data`), con el formato que
  lee `research/grafo/impacto.py --db`. Cada navegador cuenta como una persona.
- **Modelo:** con `GEMINI_API_KEY` razona Gemini; con `ANTHROPIC_API_KEY`, Claude (Opus 5.5 por defecto). Sin
  ninguna, Mu muestra la evidencia ordenada sin redactar.

## Instalar (una vez, unos 15 minutos)

Necesitas una cuenta en [Fly.io](https://fly.io) con tarjeta registrada y su herramienta `fly` instalada
(`curl -L https://fly.io/install.sh | sh`). Todo se corre desde la raíz del repo, en tu computadora.

```bash
fly auth login
fly apps create mu-cerebro            # si el nombre está tomado, elige otro y cámbialo en mu-web/fly.toml
fly volumes create mu_datos --region scl --size 1 -a mu-cerebro
fly secrets set -a mu-cerebro MU_CLAVE_ACCESO='una-frase-larga-que-compartirás' ANTHROPIC_API_KEY='sk-ant-...'
fly deploy . --config mu-web/fly.toml --dockerfile mu-web/Dockerfile
```

Escribe las claves solo en tu terminal: nunca en un chat, en el repo ni en un commit. Usa una clave de acceso larga
(cuatro o más palabras). En la consola de Anthropic, pon un **tope de gasto mensual** a esa clave de API.

Listo: Mu queda en `https://mu-cerebro.fly.dev`. Comparte la dirección y la clave por separado.

## Actualizar el cerebro solo

Cada push a `main` que cambie nodos, el registro de fuentes o el servidor vuelve a desplegar Mu
(`.github/workflows/deploy-mu-web.yml`). Se activa con un secreto del repo:

```bash
fly tokens create deploy -a mu-cerebro    # copia el token que imprime
```

En GitHub: Settings → Secrets and variables → Actions → New repository secret → `FLY_API_TOKEN`. Sin ese secreto, el
workflow no hace nada. A mano: el mismo `fly deploy` de arriba.

## Tareas comunes

| Para | Comando |
|---|---|
| Cambiar la clave (cierra todas las sesiones) | `fly secrets set -a mu-cerebro MU_CLAVE_ACCESO='nueva-frase'` |
| Ver qué pasa | `fly logs -a mu-cerebro` |
| Ver quién entró al falso Mu | `fly ssh console -a mu-cerebro -C "cat /data/senuelo.log"` |
| Bajar los registros para medir impacto | `fly ssh console -a mu-cerebro -C "tar czf /tmp/mu.tgz -C /data consultas temas usos"` y luego `fly ssh sftp get /tmp/mu.tgz mu.tgz -a mu-cerebro`; descomprimir en `mu-datos/` y correr `python research/grafo/impacto.py --db mu-datos` |
| Apagarlo | `fly scale count 0 -a mu-cerebro` |

## Falso Mu (señuelo)

Si alguien consigue una clave y no es la real, puede caer en un falso Mu. Con `MU_CLAVE_SENUELO` definida, esa
segunda clave abre la misma página, con la misma forma de cookie, pero con un cerebro mínimo: dos nodos genéricos,
tres libros clásicos, nivel N1, sin modelo que redacte y sin guardar nada. Cada ingreso y cada pedido queda en
`/data/senuelo.log` y en `fly logs` como `ALERTA señuelo`, con hora, IP y navegador.

```bash
fly secrets set -a mu-cerebro MU_CLAVE_SENUELO='la-clave-señuelo'
fly ssh console -a mu-cerebro -C "cat /data/senuelo.log"   # quién entró al señuelo
```

La clave señuelo nunca va en el repo. Solo funciona si también hay `MU_CLAVE_ACCESO`, y se ignora si es igual a ella.
No protege el contenido real, que sigue público en GitHub y en la página de claude.ai: sirve para distraer y para
avisarte de que alguien está probando claves.

## Costo aproximado

La máquina se apaga sola cuando nadie entra y despierta con la primera visita, en unos segundos. Con poco uso, cuesta
menos de US$5 al mes, más el disco (US$0,15 al mes por 1 GB). El gasto grande es el uso de la API del modelo: lo
controlan los límites y el tope de gasto.

## Límites

- La clave es compartida: no sabes quién es quién, solo cuántos navegadores distintos entraron. Si necesitas eso,
  pon Cloudflare Access delante (entrada con código por correo).
- Los registros de la web viven en el disco de Fly, aparte de los de la página en claude.ai. La rutina semanal solo
  lee los de claude.ai; para sumarlos, bájalos como se indica arriba.
- El repo es público: el contenido del cerebro ya se puede leer en GitHub. La clave protege tu gasto en la API y los
  registros de uso, no el contenido.
- Probado con servidores simulados y en navegador real: entrada, límites y redacción. El despliegue en Fly no se probó
  desde aquí, porque esta sesión no tiene acceso a Fly. Si la región `scl` no está disponible, usa `gru`
  (São Paulo) en `fly.toml` y en el comando del disco.
