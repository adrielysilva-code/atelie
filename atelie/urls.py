from django.urls import path
from . import views

app_name = "atelie"

urlpatterns = [
    path("", views.login, name="login"),
    path("inicio/", views.inicio, name="inicio"),
    path("produtos/", views.produtos, name="produtos"),
]