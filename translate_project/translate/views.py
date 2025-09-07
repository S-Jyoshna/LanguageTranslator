from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from googletrans import Translator, LANGUAGES
from .models import TranslationHistory


# ------------------ Register ------------------
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')  # optional, you can extend model later
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        # Check passwords match
        if password != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        # Check username exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        # Check email exists
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('register')

        # Create user
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        messages.success(request, "User registered successfully. Please login.")
        return redirect('login')

    return render(request, 'translate/register.html')


# ------------------ Login ------------------
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')

    return render(request, 'translate/login.html')


# ------------------ Logout ------------------
def logout_view(request):
    logout(request)
    return redirect('login')


# ------------------ Home ------------------
@login_required
def home(request):
    languages = LANGUAGES
    return render(request, 'translate/home.html', {'languages': languages})


# ------------------ Translation ------------------
@login_required
def translate_text(request):
    translated_text = ""
    text = ""
    detected_lang = ""
    if request.method == 'POST':
        text = request.POST.get('text')
        dest_lang = request.POST.get('dest_lang')
        if text and dest_lang:
            translated = Translator().translate(text, dest=dest_lang)
            translated_text = translated.text
            detected_lang = translated.src

            TranslationHistory.objects.create(
                user=request.user,
                original_text=text,
                translated_text=translated_text,
                source_language=LANGUAGES.get(detected_lang, detected_lang),
                target_language=LANGUAGES.get(dest_lang, dest_lang)
            )

    languages = LANGUAGES
    return render(request, 'translate/home.html', {
        'translated_text': translated_text,
        'text': text,
        'detected_lang': LANGUAGES.get(detected_lang, detected_lang),
        'languages': languages
    })


# ------------------ History ------------------
@login_required
def history(request):
    records = TranslationHistory.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'translate/history.html', {'records': records})
# translate/views.py
from django.shortcuts import get_object_or_404

@login_required
def delete_history(request, id):
    record = get_object_or_404(TranslationHistory, id=id, user=request.user)
    record.delete()
    messages.success(request, "History entry deleted successfully.")
    return redirect('history')
