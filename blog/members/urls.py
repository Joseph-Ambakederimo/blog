from django.urls import path
from .views import *

urlpatterns = [
    path("register/", Register, name="register"),
    path("panel/change/pass/", change_pass, name="change_pass"),
    path('login/', login, name='login'),
    path('logout/', logout, name="logout"),
]
