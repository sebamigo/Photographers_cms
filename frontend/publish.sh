# publish.sh
#!/bin/bash

# Publish the frontend to the Django server
docker-compose exec web python manage.py collectstatic --noinput