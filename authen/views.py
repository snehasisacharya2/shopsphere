from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout # 🌟 Alias imports to prevent conflicts
from django.contrib.auth.decorators import login_required
from base.models import CartModel

# Create your views here.

def register(request):
    if request.method == 'POST':
        if User.objects.filter(username=request.POST['username']).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})
        
        u = User.objects.create(
            first_name=request.POST['fname'],
            last_name=request.POST['lname'],
            email=request.POST['email'],
            username=request.POST['username']
        )
        u.set_password(request.POST['password'])
        u.save()
        return redirect('login') # 🌟 Updated route name
        
    return render(request, 'register.html')


def login_view(request): # 🌟 Renamed to login_view to prevent over-riding
    if request.method == 'POST':
        u = authenticate(username=request.POST['username'], password=request.POST['password'])
        if u:
            auth_login(request, u) # 🌟 Uses aliased Django core login smoothly
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Incorrect username or password'})
            
    return render(request, 'login.html')


@login_required(login_url='login') # 🌟 Updated route target name
def logout_view(request): # 🌟 Renamed to logout_view
    auth_logout(request)  # 🌟 Uses aliased Django core logout
    return redirect('login')


@login_required(login_url='login')
def profile(request):
    cartproducts_count = CartModel.objects.filter(host=request.user).count()
    return render(request, 'profile.html', {'cartproducts_count': cartproducts_count})


@login_required(login_url='login')
def update_profile(request):
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('fname')
        user.last_name = request.POST.get('lname')
        user.email = request.POST.get('email')
        user.save()
        return redirect('profile')
        
    return render(request, 'update.html')
