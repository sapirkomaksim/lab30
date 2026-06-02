from django.http import HttpResponseForbidden

class PharmacyPracticeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        # Код тут виконується один раз під час запуску сервера

    def __call__(self, request):
        # ----------------------------------------------------
        # ЕТАП ЗАПИТУ (До того, як запит потрапить у views.py)
        # ----------------------------------------------------
        
        # Завдання 2: Вивід повідомлення на HTTP-запит
        print(f"➡️ [MIDDLEWARE] Новий запит: {request.method} {request.path}")

        # Завдання 3: Взаємодія з контекстом (додаємо власні дані до запиту)
        request.custom_student_message = "Дані успішно пропущені через Middleware!"

        # Завдання 4: Фільтрація/Блокування запитів
        # Наприклад, блокуємо запит, якщо в URL є параметр ?block=true
        if request.GET.get('block') == 'true':
            print("🚫 [MIDDLEWARE] Увага! Запит заблоковано фільтром.")
            return HttpResponseForbidden("<h1>Доступ заборонено!</h1><p>Спрацював захист Middleware.</p>")

        # Передаємо запит далі у views.py
        response = self.get_response(request)

        # ----------------------------------------------------
        # ЕТАП ВІДПОВІДІ (Після того, як views.py відпрацював)
        # ----------------------------------------------------
        
        # Завдання 2: Вивід повідомлення на HTTP-відповідь
        print(f"⬅️ [MIDDLEWARE] Відповідь сформована. Статус: {response.status_code}")

        return response