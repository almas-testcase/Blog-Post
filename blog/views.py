from django.shortcuts import render
from .forms import BlogForm

# Create your views here.
def blog(request):
    if request.method == 'POST':
        form = BlogForm(request.POST)
        if form.is_valid():
            form.save()
            print(form.cleaned_data)
    else:
        form = BlogForm()
    return render(request,'blog.html',{'form' : form})