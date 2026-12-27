FROM nginx:alpine
LABEL description="Statik web sitesi sunan Nginx konteyneri"
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY html/ /usr/share/nginx/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
