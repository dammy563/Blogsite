from django.urls import path
from .views import PostListView

urlpatterns = [
    path("view-post/", PostListView.as_view(), name="view_post"),
]