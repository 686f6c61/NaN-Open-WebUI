# Guia paso a paso, sin saber nada de Docker

Sigue estos pasos en orden y no te equivocaras. No necesitas saber programar.
Tiempo: unos 10-15 minutos la primera vez.

Version actual: **v1.1.0**. Cambios: [CHANGELOG.md](CHANGELOG.md).

> Que es Docker, en una frase: un programa que ejecuta esta app dentro de una "caja"
> ya preparada, para que no tengas que instalar nada raro. Lo instalas una vez y ya.

---

## Paso 1 - Instalar Docker (una sola vez)

**Windows o Mac:** instala **Docker Desktop**.
1. Entra en https://www.docker.com/products/docker-desktop/
2. Descarga el instalador de tu sistema (Windows o Mac) y abrelo.
3. Sigue "Siguiente / Aceptar" hasta el final. Reinicia si te lo pide.
4. Abre **Docker Desktop** y **dejalo abierto**. Cuando la ballena de arriba/abajo
   este fija (no animada), Docker esta listo.

**Linux (Ubuntu/Debian):** abre un terminal y pega:
```bash
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER
```
Despues **cierra sesion y vuelve a entrar** (para que el cambio surta efecto).

> Importante (Windows/Mac): Docker Desktop tiene que estar **abierto** cada vez que uses
> la app. Si lo cierras, la web dejara de funcionar hasta que lo abras otra vez.

---

## Paso 2 - Conseguir tu clave de NaN (API key)

1. Entra en https://nan.builders y crea tu cuenta / inicia sesion.
2. Busca la seccion de **API keys** y crea una.
3. Copiala entera. Empieza por `sk-...`. **Guardala**, la necesitas en el Paso 4.

> Esta clave es tuya y privada. No la enseñes ni la subas a ningun sitio.

---

## Paso 3 - Descargar esta carpeta

1. Descarga el proyecto en este enlace:
   **https://github.com/686f6c61/NaN-Open-WebUI/archive/refs/heads/main.zip**
2. **Descomprimelo** en un sitio facil de encontrar (por ejemplo el Escritorio). Si te han
   pasado la carpeta por otro lado, tambien vale.

Deberias tener una carpeta con estos archivos dentro: `docker-compose.yml`,
`.env.example`, `setup.sh`, `README.md`, etc.

---

## Paso 4 - Poner tu clave (el unico paso "manual")

Hay que crear un archivo llamado `.env` con tu clave dentro. Elige tu sistema:

### En Windows
1. Entra en la carpeta. Haz una **copia** del archivo `.env.example` y a la copia
   **renombrala** a `.env` (sin nada delante, solo `.env`).
   - Si Windows no te deja ponerle ese nombre, ponlo desde el Bloc de notas:
     Abre el Bloc de notas -> Archivo -> Guardar como -> en "Tipo" elige "Todos los
     archivos" -> nombre `.env` -> guardalo en la carpeta.
2. Abre el archivo `.env` con el **Bloc de notas**.
3. Busca la linea que pone `NAN_API_KEY=sk-pon-aqui-tu-api-key` y **sustituye**
   `sk-pon-aqui-tu-api-key` por **tu clave** (la del Paso 2). Debe quedar asi:
   ```
   NAN_API_KEY=sk-tu-clave-de-verdad
   ```
4. Faltan tres claves secretas que en Mac y Linux genera `setup.sh`. Abre
   **PowerShell** (busca "PowerShell" en el menú Inicio) y pega esta línea:
   ```
   $b = New-Object byte[] 32; [Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($b); ($b | ForEach-Object { $_.ToString("x2") }) -join ""
   ```
   Saldrá una ristra de 64 letras y números. Ejecútala **tres veces** y pega cada
   resultado en el `.env`:
   - el primero en `WEBUI_SECRET_KEY=`
   - el segundo en `SEARXNG_SECRET=`
   - el tercero en `OPEN_TERMINAL_API_KEY=` **y también** en la línea
     `TERMINAL_SERVER_CONNECTIONS`, en lugar de `PON_AQUI_OPEN_TERMINAL_API_KEY`
5. **Guarda** (Archivo -> Guardar) y cierra.

### En Mac o Linux (lo hace solo)
1. Abre un terminal **dentro de la carpeta**:
   - Mac: arrastra la carpeta al icono de Terminal, o abre Terminal y escribe `cd ` y
     arrastra la carpeta detras, y pulsa Enter.
   - Linux: clic derecho en la carpeta -> "Abrir en terminal".
2. Pega esto y pulsa Enter:
   ```bash
   ./setup.sh
   ```
3. Te creara el `.env` y generara los secretos locales. Ahora abrelo y pon tu clave en
   la linea `NAN_API_KEY=` (con cualquier editor de texto), y guarda.

> Reglas para no fallar con el `.env`:
> - El archivo se llama **`.env`** exacto (con el punto delante, sin `.txt` al final).
> - **No** pongas comillas alrededor de la clave. Asi NO: `NAN_API_KEY="sk-..."`.
> - **No** dejes espacios: asi NO: `NAN_API_KEY = sk-...`. Asi SI: `NAN_API_KEY=sk-...`.

---

## Paso 5 - Arrancar la app

1. Abre un terminal **dentro de la carpeta** (igual que en el Paso 4):
   - **Windows 11**: clic derecho dentro de la carpeta -> "Abrir en Terminal".
   - **Windows 10**: abre la carpeta, haz clic en la barra de la ruta de arriba,
     escribe `powershell` y pulsa Enter.
   - **Mac/Linux**: como en el Paso 4.
2. Pega esto y pulsa Enter:
   ```bash
   docker compose up -d
   ```
3. La primera vez tardara unos minutos (esta descargando la app). Cuando termine y
   vuelva a aparecer la linea para escribir, ya esta.

---

## Paso 6 - Entrar

1. Abre tu navegador (Chrome, Firefox, Edge...) y ve a:

   **http://localhost:3000**

2. La primera vez te pedira crear una cuenta. La **primera cuenta es la de
   administrador** (la tuya). Pon tu email y una contraseña y entra.
3. En la caja del chat ya viene elegido `deepseek-v4-flash`: a chatear. Para
   agentes y codigo prueba tambien `glm5.3-flash` o `qwen3.8-flash`.

Ya esta. Lo tienes funcionando.

> **Otras personas de tu casa o equipo:** nadie puede registrarse por su cuenta.
> Les creas tú la cuenta en *Ajustes > Usuarios*, botón «+», y entran desde
> su navegador con el email y la contraseña que les des.

> **Buscar en internet:** viene activado (menu **+** de la caja del chat,
> *Busqueda Web*): pregunta lo que quieras. El modelo buscara en internet y te
> respondera citando las fuentes. Funciona sin configurar nada y sin ninguna API key:
> ya viene incluido un buscador propio (SearXNG). Funciona con cualquier modelo.

> **Generar imagenes:** en el chat, abre el menu **+** de la caja de texto y
> comprueba que **Imagen** esta encendida. Escribe "genera una imagen de..." y envia. La
> imagen la dibuja `qwen-image-2.1` de NaN y tarda alrededor de un minuto: espera.
> Si sigue seleccionado `deepseek-v4-flash`, esta bien: ese es el modelo de chat.
> Prueba por ejemplo: `Genera una imagen de un faro en la costa gallega al atardecer
> con el texto "NaN" pintado en la torre`. Asi queda:

![Ejemplo de imagen generada en el chat](assets/chat-imagen.jpg)

---

## Para apagarlo y volver a encenderlo

- **Apagar** (no borra nada): en el terminal dentro de la carpeta:
  ```bash
  docker compose down
  ```
- **Encender otra vez**:
  ```bash
  docker compose up -d
  ```
  (Acuerdate, en Windows/Mac, de tener **Docker Desktop abierto**.)

Encenderla no la actualiza: la version va fijada en el `.env`. Para actualizar, sigue el
apartado "Como actualizar" del [CHANGELOG](CHANGELOG.md), y haz antes una copia.

Tus chats y tu cuenta se guardan; no se pierden al apagar.

---

## Si algo va mal (errores tipicos)

| Lo que ves | Que pasa | Como se arregla |
|---|---|---|
| `Falta NAN_API_KEY` | No creaste el `.env` o no tiene la clave | Repite el Paso 4 con cuidado |
| `Falta SEARXNG_SECRET` | Tu `.env` es antiguo o lo copiaste sin generar secretos | Ejecuta `./setup.sh` o rellena `SEARXNG_SECRET` con `openssl rand -hex 32` |
| La web no carga / "no se puede conectar" | Docker Desktop esta cerrado | Abrelo y espera a que la ballena se quede fija |
| Entras pero **no hay modelos** | La clave esta mal escrita o caducada | Revisa el `.env` (sin comillas ni espacios) y vuelve a `docker compose up -d` |
| `port is already allocated` / puerto ocupado | El 3000 lo usa otra cosa | En el `.env` cambia `WEBUI_PORT=3000` por `WEBUI_PORT=3001` y entra en `http://localhost:3001` |
| `You have used this period's credits` | Has gastado los creditos de NaN del periodo | Elige `qwen4-35b-a3b` o `gemma4`, que no gastan creditos |
| `docker: command not found` | Docker no esta instalado | Repite el Paso 1 |
| Una **foto** da "no soporta imagenes" | El modelo no tiene marcada la capacidad de vision | Todos los modelos de chat de NaN aceptan imagenes: activa *Vision* en Ajustes > Modelos para ese modelo |
| Pides una foto y responde texto / no sale imagen | No esta activa la herramienta **Imagen** | Enciende **Imagen** en el menu **+** y pidelo de forma explicita: "genera una imagen de..." |
| Generar imagenes falla | Falta acceso `inference-tier`, cuota, rate limit o tamaño valido | Revisa tu cuenta de NaN, espera unos segundos si has generado varias seguidas, y usa tamaños como `512x512` o `1024x1024` |
| No puedo entrar desde otro equipo de casa | La web escucha solo en tu equipo por defecto | Pon `WEBUI_BIND=0.0.0.0` y `CORS_ALLOW_ORIGIN=http://IP-de-tu-equipo:3000` en el `.env` y entra con `http://IP-de-tu-equipo:3000` |

> Tras cualquier cambio en el `.env`, vuelve a ejecutar `docker compose up -d` para que
> se aplique.

---

## Si te atascas, que te ayude una IA

No te sale algo? Pidselo a un asistente de IA y que te guie (o lo haga por ti). Como los
modelos los pones tu desde NaN, puedes aprovecharlos tambien para esto:

1. Instala un asistente de IA con terminal, por ejemplo **OpenCode** (https://opencode.ai),
   o similar (Cline, Continue, Cursor...).
2. Configuralo como proveedor compatible con OpenAI:
   - URL base: `https://api.nan.builders/v1`
   - API key: tu clave de NaN
   - Modelo: por ejemplo `deepseek-v4-flash`, o `glm5.3-flash` / `qwen3.8-flash` para coding agéntico
3. Abrelo **dentro de esta carpeta** y dile en lenguaje normal lo que quieres, por ejemplo:
   > "Quiero levantar esta imagen Docker para usar Open WebUI con NaN. Guiame paso a paso
   > segun el README y la guia, y avisame si me equivoco en algo."
4. Cuando funcione, **guarda la web en los favoritos** del navegador
   (`http://localhost:3000`) para abrirla con un clic.

Asi usas los propios modelos de NaN para montarte la herramienta de NaN.

---

## Que NO hacer

- **No** compartas tu archivo `.env`: lleva tu clave. Si pasas la carpeta a alguien,
  pasala **sin** el `.env`.
- **No** edites el `docker-compose.yml` ni el `Dockerfile` si no sabes lo que haces;
  todo lo que necesitas cambiar esta en el `.env`.
- **No** pongas tu clave dentro de un chat, un grupo o una captura de pantalla.

Si te atascas, mira la [solucion de problemas de la wiki](https://github.com/686f6c61/NaN-Open-WebUI/wiki/Soluci%C3%B3n-de-problemas) o copia
el mensaje de error exacto y pidelo en la comunidad de NaN.
