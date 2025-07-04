from django.shortcuts import render , redirect
from .forms import SingupForm
from post.models import PostModel
from post.forms import PostForm
from django.contrib import messages


from django.contrib.auth.forms import AuthenticationForm , PasswordChangeForm , SetPasswordForm
from django.contrib.auth import authenticate , login , logout , update_session_auth_hash

from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator

from django.contrib.auth.views import LoginView,LogoutView

from django.views.generic import CreateView ,UpdateView ,DeleteView, DetailView
from django.urls import reverse_lazy


# Create your views here.
def signup(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            form = SingupForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request,'Account created successfully.')
        else:
            form = SingupForm()
        return render(request,'signup.html', {'form' : form})
    else:
        return redirect('profile')


# def user_login(request):
#     if not request.user.is_authenticated:
#         if request.method == 'POST':
#             form = AuthenticationForm(request = request , data = request.POST)
#             if form.is_valid():
#                 username = form.cleaned_data['username']
#                 userpass = form.cleaned_data['password']

#                 user = authenticate(username = username ,password = userpass)
#                 if user is not None:
#                     login(request,user)
#                     return redirect('profile')
#         else:
#             form = AuthenticationForm()
#         return render(request,'login.html', {'form' : form})
#     else:
#         return redirect('profile')



class user_login_view(LoginView):
    template_name = 'login.html'

    def form_valid(self, form):
        messages.success(self.request , "Logged in successfully.")
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request , "Wrong user credentials.")
        return super().form_invalid(form)
    
    def get_success_url(self):
       return reverse_lazy('profile')
    
        # def get_context_data(self, **kwargs):                 # for 'type'
    #     context = super().get_context_data(**kwargs)
    #     context['type'] = 'Login'
    #     return context



@login_required
def profile(request):
    if request.user.is_authenticated:
        all_posts = PostModel.objects.all()
        return render(request,'profile.html',{'all_posts' : all_posts})
    else:
        return redirect('login')


@login_required
def user_logout(request):
    logout(request)
    return redirect('login')



@login_required
def change_pass(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user = request.user , data = request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request,user)
            return redirect('profile')
    else:
        form = PasswordChangeForm(user = request.user)
    return render(request,'change_pass.html', {'form' : form})

@login_required
def set_pass(request):
    if request.method == 'POST':
        form = SetPasswordForm(user = request.user , data = request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request,user)
            return redirect('profile')
    else:
        form = SetPasswordForm(user = request.user)
    return render(request,'set_pass.html', {'form' : form})



# @login_required
# def edit_post(request, id):
#     item = PostModel.objects.get(pk=id)
#     form =  PostForm(instance=item)
#     if request.method == 'POST':
#         form = PostForm(request.POST , instance=item)
#         if form.is_valid():
#             form.save()
#             return redirect('profile')
#     else:
#         form = PostForm(instance=item)
#     return render(request,'edit_post.html', {'form': form})


method_decorator(login_required , name = 'dispatch')
class edit_post_class_view(UpdateView):
    model = PostModel
    form_class = PostForm
    template_name = 'edit_post.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('profile')



# @login_required
# def delete_post(request , id):
#     item = PostModel.objects.get(pk=id)
#     item.delete()
#     return redirect('profile')

method_decorator(login_required , name = 'dispatch')
class delete_post_class_view(DeleteView):
    model = PostModel
    template_name = 'delete_class_based_view.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('profile')


class details_view(DetailView):
     model = PostModel
     pk_url_kwarg = 'id'
     template_name = 'post_details.html'
     context_object_name = 'post'         # eta diyechi karon ,amr post model e kono edit/delete context nei ,tai default vabe use korar jonno eta dewa