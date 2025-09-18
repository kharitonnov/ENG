from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Word
from django.contrib import messages


def home(request):
    return render(request, 'words/home.html')


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('my_words')
    else:
        form = AuthenticationForm()
    return render(request, 'words/login.html', {'form': form})


def user_register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('my_words')
    else:
        form = UserCreationForm()
    return render(request, 'words/register.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('home')


@login_required
def add_word(request):
    if request.method == 'POST':
        term = request.POST['term']
        definition = request.POST['definition']
        Word.objects.create(user=request.user, term=term, definition=definition)
        messages.success(request, 'Слово добавлено!')
        return redirect('my_words')
    return render(request, 'words/add_word.html')


@login_required
def my_words(request):
    words = Word.objects.filter(user=request.user)
    return render(request, 'words/my_words.html', {'words': words})


@login_required
def delete_word(request, word_id):
    word = get_object_or_404(Word, id=word_id, user=request.user)
    word.delete()
    return redirect('my_words')


@login_required
def learn_words(request):
    words = Word.objects.filter(user=request.user).order_by('id')

    if not words:
        return render(request, 'words/learn.html', {'word': None})

    i = request.GET.get('i', '0')
    try:
        index = int(i)
    except (ValueError, TypeError):
        index = 0

    count = len(words)

    if index < 0:
        index = 0
    if index >= count:
        index = count - 1

    current_word = words[index]

    if index == 0:
        prev_index = count - 1
    else:
        prev_index = index - 1

    if index == count - 1:
        next_index = 0
    else:
        next_index = index + 1

    flip = request.GET.get('flip', '0')
    show_def = True if flip == '1' else False

    return render(request, 'words/learn.html', {
        'word': current_word,
        'prev_index': prev_index,
        'next_index': next_index,
        'index': index,
        'show_def': show_def,
    })
