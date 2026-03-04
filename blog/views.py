from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views.generic import ListView, CreateView
from .models import Post
from django.shortcuts import redirect
from django.http import HttpResponse


class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"
    queryset = Post.objects.filter(published=True)
    paginate_by = 10


class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post

def about(request):
    return render(request, "blog/about.html")




def contact(request):
    return render(request, "blog/contact.html")

def features(request):
    return render(request, "blog/features.html")

def index(request):
    return render(request, "blog/index.html")





