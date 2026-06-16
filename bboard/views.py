from django.shortcuts import render, get_object_or_404
from .models import Bb
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def index(request):
    bbs = Bb.objects.all()
    return render(request, 'bboard/index.html', {'bbs': bbs})

def detail(request, pk):
    bb = get_object_or_404(Bb, pk=pk)
    return render(request, 'bboard/detail.html', {'bb': bb})


def active_users_api(request):
    active_users = User.objects.filter(is_active=True)

    users_data = []
    for user in active_users:
        users_data.append({
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'date_joined': user.date_joined.strftime('%Y-%m-%d %H:%M:%S'),
            'is_staff': user.is_staff
        })

    return JsonResponse(users_data, safe=False, json_dumps_params={'ensure_ascii': False})


def show_users(request):
    messages.success(request, 'Данные успешно загружены из базы!')


    return render(request, 'bboard/users_list.html')


from django.shortcuts import HttpResponse
from django.core.mail import send_mail
from django.conf import settings


def send_recovery_email(request):

    subject = 'Восстановление пароля на сайте'
    message = 'Здравствуйте! \n\nВаш временный пароль для входа: DjangoRules2026! \nПожалуйста, смените его в личном кабинете.'

    send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.EMAIL_HOST_USER],  # Отправляем самому себе
        fail_silently=False,  # False значит, что если будет ошибка, Django покажет её на экране
    )

    return HttpResponse("<h2>Письмо с новым паролем успешно отправлено! Проверьте почту. Привет мужик</h2>")


from django.shortcuts import render
from django.views.decorators.cache import cache_page
from .models import Task

# Декоратор кэширует страницу на 60 секунд * 15 = 15 минут
@cache_page(60 * 15)
def task_list(request):
    # Этот запрос к БД сработает только 1 раз в 15 минут
    tasks = Task.objects.all()
    return render(request, 'bboard/task_list.html', {'tasks': tasks})


from django.shortcuts import HttpResponse
from django.core.mail import send_mail
from django.conf import settings


def send_to_evgenii(request):

    subject = 'Тема письма из Django'
    message = 'Андрей лох'

    recipients = ['tishenkoevgenii.95@gmail.com']

    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=recipients,
            fail_silently=False,  # Если будет ошибка SMTP, Django выбросит исключение
        )
        return HttpResponse("<h2>Письмо на адрес tishenkoevgenii.95@gmail.com успешно отправлено!</h2>")

    except Exception as e:
        return HttpResponse(f"<h2>Ошибка при отправке: {e}</h2>")


from django.shortcuts import render
from django.core.cache import cache
from .models import Task
import time


def cached_task_list(request):
    # Пытаемся достать готовый список задач из Redis по ключу
    tasks = cache.get('redis_tasks_key')

    if not tasks:
        # Если в Redis ничего нет (кэш пуст или просрочен), берем данные из БД
        tasks = list(Task.objects.all())

        # Имитируем тяжелый/долгий запрос к базе данных
        time.sleep(2)

        # Записываем данные в Redis под ключом на 5 минут (300 секунд)
        cache.set('redis_tasks_key', tasks, 300)
        print("Данные взяты из БД и сохранены в Redis!")
    else:
        print("Данные успешно извлечены напрямую из Redis!")

    return render(request, 'bboard/task_list.html', {'tasks': tasks})


from django.shortcuts import render
from django.utils.cache import patch_response_headers
from .models import Task


def client_cached_view(request):
    tasks = Task.objects.all()

    # Формируем стандартный HTTP-ответ
    response = render(request, 'bboard/task_list.html', {'tasks': tasks})

    # Настраиваем кэширование на стороне КЛИЕНТА (браузера) на 60 секунд.
    # Функция добавит заголовки Cache-Control (max-age=60) и Expires.
    patch_response_headers(response, cache_timeout=60)

    return response