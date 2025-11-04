# frontend/Dockerfile
FROM nginx:alpine

# Remove default static files
RUN rm -rf /usr/share/nginx/html/*

# Copy custom nginx config file
COPY nginx.conf /etc/nginx/conf.d/default.conf
# Copy your static site into the nginx html folder
# (index.html, styles.css, any images or assets)
COPY index.html style.css /usr/share/nginx/html/

# Expose port 80
EXPOSE 80

# Nginx image runs nginx by default, no CMD needed
