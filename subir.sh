#!/data/data/com.termux/files/usr/bin/bash
# Crea el repo público en la organización y sube todo
ORG="BOOS-TYLINK"
REPO="chat"
gh auth status >/dev/null 2>&1 || gh auth login
git init -b main
git add .
git commit -m "Bot de órdenes inicial"
gh repo create "$ORG/$REPO" --public --source=. --push
gh repo edit "$ORG/$REPO" --enable-issues --enable-discussions
read -rsp "Pega tu GEMINI_API_KEY: " KEY; echo
gh secret set GEMINI_API_KEY --repo "$ORG/$REPO" --body "$KEY"
gh issue create --repo "$ORG/$REPO" --title "Mensajes" --body "Hilo público"
echo "Listo: https://github.com/$ORG/$REPO"
echo "Falta activar: Settings > Actions > General > Read and write permissions"
