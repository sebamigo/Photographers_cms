# Photographers CMS

Photographers CMS is a Django CMS-based tool for photographers.

It is a very early version and a leisure project, and still has a lot of room for improvement.

It basically consists of various modules designed for photographers. It offers the following features:
- Various CMS blocks: For building a simple website
- BastiPano: Create and host 360-degree tours based on  [Pannellum](https://pannellum.org)
- Gallerydrop: Image rating and feedback tool
Espocrm Connector: Sample implementation for connecting  [EspoCRM](https://github.com/espocrm/espocrm) 


## Get Started

Install and run:
1. Setup frontend:
   ```
   cd /frontend && npm install
   npm run build
   ```
2. If necessary, make the .sh files executable
   ```
   chmod +x gallerydrop-build.sh bastipano-build.sh modernbusiness-build.sh moderngallery-build.sh
   ```
3. Run Docker
   ```
   cd .. && docker compose -f 'docker-compose.yaml' up -d --build
   ```
5. Open http://localhost:1337 and login with user: "admin" password: "admin"

To install django CMS 4 by hand type the following commands:
1. Create virtual environment and activate it
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install Django, django CMS and other required packages
   ```
   python -m pip install pip-tools
   pip-compile app/requirements.in
   pip install -r app/requirements.txt
   ```
3. Create project `<<project_name>>` using this template
   ```
   djangocms <<project_name>>
   cd <<project_name>>
   ```
4. Run testserver
   ```
   ./manage.py runserver
   ```

## Run in Production:

1. Create .env.prod
   ```
   DEBUG=0
   SECRET_KEY=[secret key]
   DJANGO_ALLOWED_HOSTS=[hosts]
   SQL_ENGINE=django.db.backends.postgresql
   SQL_DATABASE=photographers
   SQL_USER=photographer
   SQL_PASSWORD=[db password]
   SQL_HOST=db
   SQL_PORT=5432
   DATABASE=postgres
   ```
2. Create .evn.prod.db
   ```
   POSTGRES_USER=photographer
   POSTGRES_PASSWORD=[db password]
   POSTGRES_DB=photographers
   ```
3. Start-Up Server and collect static files to serve my nginx
   ```
   docker-compose -f docker-compose.prod.yml up -d --build
   docker-compose -f docker-compose.prod.yml exec web python manage.py migrate --noinput
   docker-compose -f docker-compose.prod.yml exec web python manage.py collectstatic --no-input --clear
   ```
4. Create a root user
   ```
   docker-compose exec web python manage.py createsuperuser
   ```