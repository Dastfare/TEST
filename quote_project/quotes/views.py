import random

from django.core.exceptions import ValidationError
from django.shortcuts import render, redirect, get_object_or_404
from quote_project.quotes.models import Quote
from quote_project.quotes.forms import QuoteForm


def random_quote(request):
    # Увеличиваем счётчик просмотров при каждом открытии
    quotes = list(Quote.objects.all())
    if not quotes:
        return render(request, 'quotes/random.html', {'quotes': None})

    # Выбор по весу
    weighted_quotes = []
    for quote in quotes:
        weighted_quotes.extend([quote] * quote.weight)

    if weighted_quotes:
        selected_quote = random.choice(weighted_quotes)
        selected_quote.views += 1
        selected_quote.save()

    return render(request, 'quotes/random.html', {'quotes': selected_quote})


def add_quote(request):
    if request.method == 'POST':
        form = QuoteForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                return redirect('random_quote')
            except Exception as e:
                form.add_error(None, f"Ошибка: {str(e)}")
    else:
        form = QuoteForm()
    return render(request, 'quotes/add.html', {'form': form})


def top_quotes(request):
    top = Quote.objects.order_by('-likes')[:10]
    return render(request, 'quotes/top.html', {'quotes': top})


def like_quote(request, quote_id):
    quote = get_object_or_404(Quote, id=quote_id)
    quote.likes += 1
    quote.save()
    return redirect('random_quote')


def dislike_quote(request, quote_id):
    quote = get_object_or_404(Quote, id=quote_id)
    quote.dislikes += 1
    quote.save()
    return redirect('random_quote')

def add_quote(request):
    if request.method == 'POST':
        form = QuoteForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                return redirect('random_quote')
            except ValidationError as e:
                form.add_error(None, e.message)
    else:
        form = QuoteForm()
    return render(request, 'quotes/add.html', {'form': form})