from django.shortcuts import render, get_object_or_404,redirect
from django.contrib.auth import  login, logout # login - вход # logout -  выход
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import PostForm

def register_view(request):
    if request.user.is_authenticated:
        return redirect('post-list')

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login_view')
    else:
        form = UserCreationForm()
        context = {
            'form': form
        }
        return render(request, template_name= "register.html" ,  context = context)

def login_view(request):
    if request.user.is_authenticated:
        return redirect('post_list')

    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('post_list')
    else:
        form = AuthenticationForm()
    context = {
        'form': form
    }
    return  render(request, template_name= "login.html", context = context)


def logout_view(request):
    logout(request)
    return redirect('login_view')

def post_list_view(request):
    posts = Post.objects.all()
    context = {
        'posts': posts
    }
    return render(request, template_name= "post.html", context = context)

@login_required(login_url='login_view')
def create_post_view(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('post_list')
    else:
        form = PostForm()

    context = {
        'form': form
    }
    return render(request, template_name= "post_form.html", context=context)

@login_required(login_url='login_view')
def update_post_view(request, pk):
    post = get_object_or_404(Post, pk=pk, user=request.user)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm
        context = {
            'form': form
        }
        return render(request, template_name= "post_form.html", context=context)


@login_required(login_url='login_view')
def delete_post_view(request, pk):
    post = get_object_or_404(Post, pk=pk, user=request.user)
    if request.method == "POST":
        post.delete()
        return redirect('post_list')
    return render(request, template_name= "delete.html", context={})