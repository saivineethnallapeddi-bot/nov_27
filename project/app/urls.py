from django.urls import path
from .views import LoginUser, RegisterUser, dashboard_page, register_page, login_page

urlpatterns = [
    # API URLs
    path('register/', RegisterUser.as_view(), name='register'),
    path("login/", LoginUser.as_view(), name="login"),

    # Frontend Pages
    path("register-page/", register_page, name="register_page"),
    path("login-page/", login_page, name="login_page"),
    path("dashboard-page/", dashboard_page, name="dashboard_page"),
]
