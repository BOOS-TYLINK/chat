# BOOS-TYLINK chat

Repo público con dos funciones:

1. **Bot de órdenes**: abre un Issue con título `bot: lo que quieras` y el bot edita `index.html`.
   Solo responde a miembros de la organización.
2. **Comentarios con la segunda cuenta**: en Termux, `di LINK mensaje`.

## Instalación (Termux)
```
unzip chat.zip && cd chat
bash subir.sh          # crea el repo y sube todo
bash termux/instalar.sh  # instala el comando di
```
Luego activa en GitHub: Settings > Actions > General > Read and write permissions.
