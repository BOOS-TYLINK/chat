import json
import os
import re
import urllib.request

HTML_FILE = "index.html"
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")

SYSTEM = (
    "Eres un editor de código HTML. Recibirás el contenido de un archivo HTML "
    "y una orden. Aplica la orden con los cambios mínimos necesarios y "
    "devuelve ÚNICAMENTE el archivo HTML completo resultante, sin explicaciones "
    "y sin bloques de código markdown."
)


def main():
    orden = f"{os.environ.get('ISSUE_TITLE', '')}\n{os.environ.get('ISSUE_BODY', '')}"
    orden = re.sub(r"^\s*bot:\s*", "", orden, flags=re.I).strip()

    with open(HTML_FILE, encoding="utf-8") as f:
        html = f.read()

    payload = {
        "systemInstruction": {"parts": [{"text": SYSTEM}]},
        "contents": [{
            "role": "user",
            "parts": [{"text": f"<html_actual>\n{html}\n</html_actual>\n\n<orden>\n{orden}\n</orden>"}],
        }],
        "generationConfig": {"maxOutputTokens": 16000},
    }
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps(payload).encode(),
        headers={
            "x-goog-api-key": os.environ["GEMINI_API_KEY"],
            "content-type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        data = json.load(r)

    partes = data["candidates"][0]["content"]["parts"]
    nuevo = "".join(p.get("text", "") for p in partes).strip()
    nuevo = re.sub(r"^```(?:html)?\s*|\s*```$", "", nuevo)

    if "<" not in nuevo:
        raise SystemExit("La respuesta no parece HTML; no se modifica nada.")

    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(nuevo + "\n")


if __name__ == "__main__":
    main()
