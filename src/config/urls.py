

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("user/api/1/", include("users.urls")),
    path("user/api/1/", include("todo.urls")),

]
