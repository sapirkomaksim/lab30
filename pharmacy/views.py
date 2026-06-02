from django.shortcuts import render, redirect
from .models import Medicine
from .forms import MedicineForm

def home(request):
    # Якщо користувач натиснув кнопку "Додати" (відправив форму)
    if request.method == 'POST':
        form = MedicineForm(request.POST)
        if form.is_valid(): # Перевіряємо, чи правильно введені дані
            form.save()     # Зберігаємо в базу даних
            return redirect('home') # Оновлюємо сторінку
    else:
        form = MedicineForm() # Якщо користувач просто зайшов на сайт, показуємо порожню форму

    # Витягуємо всі ліки для таблиці
    medicines = Medicine.objects.all()
    return render(request, 'index.html', {'medicines': medicines, 'form': form})