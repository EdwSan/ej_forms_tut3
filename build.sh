
pip install -r requirements2.txt

python manage.py migrate

echo "from django.contrib.auth import get_user_model; import os; username= os.environ.get('DJANGO_SUPERUSER_USERNAME'); email= os.environ.get('DJANGO_SUPERUSER_EMAIL'); password= os.environ.get('DJANGO_SUPERUSER_PASSWORD'); User = get_user_model(); user = User.objects.filter(username=username).exists() or User.objects.create_superuser(username, email, password)" | python manage.py shell  
