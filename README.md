# Django template for a new django CMS 4 project

A Django template for a typical django CMS installation with no 
special bells or whistles. It is supposed as a starting point 
for new projects.

If you prefer a different set of template settings, feel free to 
create your own templates by cloning this repo.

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