
import os
import django
import sys

# Setup Django environment
sys.path.append('/Users/kimhyejin/RE_Boot/backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'reboot_backend.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

def create_admin():
    username = 'admin'
    password = 'admin123'
    email = 'admin@reboot.com'
    
    if not User.objects.filter(username=username).exists():
        User.objects.create_superuser(username=username, email=email, password=password, nickname='AdminUser', role='ADMIN')
        print(f"Superuser created: {username} / {password}")
    else:
        u = User.objects.get(username=username)
        u.is_staff = True
        u.is_superuser = True
        u.role = 'ADMIN'
        u.set_password(password)
        u.save()
        print(f"Superuser {username} updated with password {password}")

if __name__ == '__main__':
    create_admin()
