from django.contrib.auth import views as auth_views
from django.contrib.auth.views import PasswordChangeView
from django.urls import path, reverse_lazy
from . views import *

urlpatterns = [
    path('register/', register, name='register'),
    path('login/', login_view, name='login'),       # 🌟 FIXED: Points to login_view, named 'login'
    path('logout/', logout_view, name='logout'),    # 🌟 FIXED: Points to logout_view, named 'logout'
    path('profile/', profile, name='profile'),
    path('profile/update/', update_profile, name='update_profile'),
    path('reset/', PasswordChangeView.as_view(template_name='reset.html', success_url=reverse_lazy('profile')), name='reset_pass'),
    path(
        'forgot-password/',
        auth_views.PasswordResetView.as_view(
            template_name='authen/password_reset_form.html',
            email_template_name='authen/password_reset_email.html',
            subject_template_name='authen/password_reset_subject.txt',
        ),
        name='password_reset',
    ),
    path(
        'forgot-password/sent/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='authen/password_reset_done.html'
        ),
        name='password_reset_done',
    ),
    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='authen/password_reset_confirm.html'
        ),
        name='password_reset_confirm',
    ),
    path(
        'reset/complete/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='authen/password_reset_complete.html'
        ),
        name='password_reset_complete',
    ),
]
