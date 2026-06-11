from django.contrib.auth.models import User


def all_users_context(request):
    users = User.objects.all()

    return {'all_users': users}