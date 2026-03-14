from django.shortcuts import render
import random
import string

def home(request):
    # Home page with your name
    return render(request, 'captchaapp/home.html', {'name': 'Your Name Here'})

def captcha_page(request):
    # Generate a random captcha string (6 characters)
    captcha_text = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return render(request, 'captchaapp/captcha.html', {'captcha_text': captcha_text})
