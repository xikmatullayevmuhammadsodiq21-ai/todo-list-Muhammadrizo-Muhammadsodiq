from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TodoViewSet

r = DefaultRouter()
r.register("todo", TodoViewSet)

urlpatterns = [
    path('', include(r.urls)),
]