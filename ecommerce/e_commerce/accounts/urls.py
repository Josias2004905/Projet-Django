from django.urls import path
from django.views.generic import RedirectView
from . import views
urlpatterns = [
    path("", RedirectView.as_view(pattern_name='login', permanent=False)),
    path("signup/", views.signup, name="signup"),
    path("profile/", views.profile, name="profile"),
]