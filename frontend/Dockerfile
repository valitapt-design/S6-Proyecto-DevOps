# Imagen base Nginx Alpine
FROM nginx:1.28-alpine

# Copiar archivos de la interfaz web
COPY src/ /usr/share/nginx/html/

# Copiar configuración de Nginx
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Puerto interno
EXPOSE 80