import os
import sys


def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library.settings')
    sys.path.insert(0, os.path.dirname(__file__))
    import django
    django.setup()
    from django.contrib.auth import get_user_model
    from django.contrib.auth.hashers import make_password
    from Accounts.models import usertable

    User = get_user_model()
    username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
    email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@example.com')
    password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', 'adminpass')

    if not User.objects.filter(username=username).exists():
        User.objects.create_superuser(username=username, email=email, password=password)
        print('Superuser created:', username)
    else:
        print('Superuser already exists:', username)

    app_username = os.environ.get('APP_ADMIN_USERNAME', email)
    app_role = os.environ.get('APP_ADMIN_ROLE', 'administrator')
    app_user, created = usertable.objects.get_or_create(
        username=app_username,
        defaults={
            'password': make_password(password),
            'role': app_role,
        },
    )
    if created:
        print('Application admin user created:', app_username)
    else:
        app_user.password = make_password(password)
        app_user.role = app_role
        app_user.save(update_fields=['password', 'role'])
        print('Application admin user updated:', app_username)


if __name__ == '__main__':
    main()
