from django.shortcuts import render
from django.urls import reverse_lazy
from .forms import  PostForm
from .models import PostModel
from django.views.generic import CreateView

# Create your views here.
# def post(request):
#     if request.method == 'POST':
#         form =  PostForm(request.POST)
#         if form.is_valid():
#             form.save()
#             print(form.cleaned_data)
#     else:
#         form =  PostForm()
#     return render(request,'post.html',{'form':form})

class postclassview(CreateView):
        model =PostModel
        form_class = PostForm
        template_name = 'post.html'
        success_url = reverse_lazy('post')      # Redirect er jonno
        def form_valid(self, form):
            return super().form_valid(form)
