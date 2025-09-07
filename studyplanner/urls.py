"""
URL configuration for studyplanner project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from accounts.views import homepage_view
from django.contrib.auth import views as auth_views
from accounts.views import load_questions
from accounts.views import save_study_plan
#from accounts import views

def redirect_to_login(request):
    return redirect('login')  # Redirects to the login page

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('', redirect_to_login, name='homepage'),  # Redirect to login first
    path('', homepage_view, name='homepage'),
    # path('home/', login_required(homepage_view), name='homepage'),  # Show homepage after login
    path('accounts/', include('accounts.urls')),
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    path('load-questions/', load_questions, name='load_questions'),
    #path('dashboard/', views.dashboard, name='dashboard'),
    path("save-study-plan/", save_study_plan, name="save_study_plan"),
]
