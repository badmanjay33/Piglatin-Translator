from django.shortcuts import render
from .utils import input_validator

# Create your views here.
def home(request):
    if request.method == 'POST':
        original_text = request.POST.get('original_text')
        translated_text = input_validator(original_text)
        context = {
            'original_text': original_text,
            'translated_text': translated_text
        }
        return render(request, 'home.html', context=context)

    if request.method == 'GET':
        return render(request, 'home.html')