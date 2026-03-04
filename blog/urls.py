from django.urls import path
from django.views import View

# from django.views import View

from .views import PostListView, about, contact, features, index

urlpatterns = [
    path("view-post/", PostListView.as_view(), name="view_post"),
    path("about/", about, name="about"),
    path("contact/", contact, name="contact"),
    path("features/", features, name="features"),
    path("index/", index, name="index")

]