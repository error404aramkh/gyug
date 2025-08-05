from django.shortcuts import render
from django.shortcuts import render, redirect
from .forms import FeedbackForm
from .models import Feedback
from django.contrib import messages


def contacts(request):
    return render(request, 'main/contacts.html')  # Шаблон для контактов

def portfolio(request):
    return render(request, 'main/portfolio.html')  # Шаблон для портфолио


def home(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Сообщение успешно отправлено!')
            return redirect('success')
    else:
        form = FeedbackForm()

    return render(request, 'main/index.html', {'form': form})


def success(request):
    return render(request, 'main/success.html')