from django.urls import path
from . import views

urlpatterns = [

    path(
        "login/",
        views.admin_login,
        name="admin_login"
    ),

    path(
        "",
        views.dashboard,
        name="dashboard"
    ),

]