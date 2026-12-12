#!/data/data/com.termux/files/usr/bin/bash
# Instala el comando "di" para comentar con la segunda cuenta
pkg install git gh -y
read -rsp "Pega el token de la segunda cuenta: " TOKEN; echo
echo "$TOKEN" > ~/.bot_token && chmod 600 ~/.bot_token
cat >> ~/.bashrc << 'EOT'
di() {
  local url="$1"; shift
  if [[ "$url" == *"/pull/"* ]]; then
    GH_TOKEN=$(cat ~/.bot_token) gh pr comment "$url" --body "$*"
  else
    GH_TOKEN=$(cat ~/.bot_token) gh issue comment "$url" --body "$*"
  fi
}
EOT
echo "Listo. Ejecuta: source ~/.bashrc"
