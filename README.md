
# Flask + Docker + Render: File‑based API (sin base de datos)

API muy simple en **Flask** que guarda JSON en un **archivo local** (`data.json`) y lo sirve después.
Ideal para clases introductorias sin complicarse con bases de datos.

## Endpoints
- `GET /api/health` → status del servicio.
- `POST /api/save` → recibe JSON y **sobrescribe** `data.json` con ese contenido.
- `GET /api/data` → devuelve el contenido de `data.json` (si existe).

> Nota: Render (free) puede tener **almacenamiento efímero**. Para demo/curso está bien; para producción, luego cambia a una DB gestionada.

---

## 1) Correr local

```bash
python -m venv .venv
# Windows
. .venv/Scripts/activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt

# Variables (o copia .env.example a .env)
export PORT=8000
# export API_KEY=mi-clave   # si quieres exigir X-API-KEY

python app.py
# abre http://127.0.0.1:8000/api/health
```

Prueba rápido:
```bash
curl -X POST http://127.0.0.1:8000/api/save   -H "Content-Type: application/json"   -d '{"device":"laptop","value":123}'

curl http://127.0.0.1:8000/api/data
```

---

## 2) Docker

```bash
docker build -t flask-file-api .
docker run -p 8000:8000 --env-file .env flask-file-api
# http://127.0.0.1:8000/api/health
```

---

## 3) Render (deploy)

1. Sube esta carpeta a GitHub.
2. En **Render** → **New +** → **Web Service** → elige el repo.
3. **Runtime**: Docker (usa el `Dockerfile`).
4. Variables de entorno:
   - `PORT=8000` (Render igual inyecta `$PORT`, este valor es para local).
   - `API_KEY` (opcional).
5. Health check path: `/api/health`. Deploy.

Guarda tu URL pública (e.g., `https://tu-servicio.onrender.com`).

---

## Cliente de ejemplo

```bash
python client_send.py --url http://127.0.0.1:8000
# o bien contra Render
python client_send.py --url https://tu-servicio.onrender.com --api-key TU_CLAVE
```

---

## Seguridad y concurrencia (apto para clase)

- **API Key opcional**: si defines `API_KEY`, el servidor exige header `X-API-KEY`.
- **Escritura atómica**: guardamos en archivo temporal y sustituimos (`os.replace`) para evitar archivos corruptos.
- **CORS** habilitado: para probar desde una página web/JS si lo deseas.

---

## ¿Por qué Render, Docker y Flask? (resumen)

- **Flask**: microframework Python, super simple para enseñar APIs.
- **Docker**: empaqueta todo (Python + libs + tu app). Misma imagen = mismo comportamiento en cualquier máquina/nube.
- **Render**: PaaS (plataforma como servicio) que construye y ejecuta tu contenedor, te da URL pública, health checks y variables de entorno.
