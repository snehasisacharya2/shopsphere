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
]
