from django.shortcuts import get_object_or_404, render, redirect
from .models import Product, CartModel
from django.db.models import F, Q
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required

# Helper function to get the current cart count for the navigation badge
def get_cart_count(request):
    if request.user.is_authenticated:
        cart_products = CartModel.objects.filter(host=request.user)
        return sum(item.quantity for item in cart_products)
    return 0

# Create your views here.
def home(request):
    if request.user.is_authenticated: 
        cartproducts_count = CartModel.objects.filter(host=request.user).count() 
    else: #
        cartproducts_count = False 
        
    no_match = False
    trend = False
    offer = False 
    
    if 'search' in request.GET: 
        search = request.GET['search'] 
        data = Product.objects.filter( 
            Q(pname__icontains=search) | Q(pdesc__icontains=search) #
        ) 
        if len(data) == 0: 
            no_match = True       
            
    elif 'category' in request.GET:
        category_name = request.GET['category']
        data = Product.objects.filter(pcategory=category_name) 
        
    elif 'trending' in request.GET:
        data = Product.objects.filter(trending=True)
        trend = True
        
    elif 'offer' in request.GET:
        data = Product.objects.filter(offer=True)
        offer = True
             
    else:
        data = Product.objects.all()
        
    # CATEGORIES PRESENT IN DB
    a = Product.objects.all()
    category = []
    for i in a:
        if i.pcategory not in category:
            category += [i.pcategory]
            
    return render(request, 'home.html', {
        'data': data, 
        'no_match': no_match, 
        'category': category,
        'cart_count': cartproducts_count, 
        'search_bar': True,
        'trend': trend,
        'offer': offer
    })

def cart(request):
    if request.user.is_authenticated:
        cartproducts = CartModel.objects.filter(host=request.user)
        tp = 0
        for i in cartproducts:
            tp += i.totalprice
    else:
        cartproducts = []
        tp = 0
        
    return render(request, 'cart.html', {
        'cartproducts': cartproducts, 
        'grand_total': tp, 
        'cart_count': get_cart_count(request)
    })

@login_required(login_url='login')
@require_POST
def addtocart(request, id):
    product = get_object_or_404(Product, pk=id)
    try:
        cp = CartModel.objects.get(pname=product.pname, host=request.user)
        CartModel.objects.filter(pk=cp.pk).update(
            quantity=F('quantity') + 1, totalprice=F('totalprice') + F('price')
        )
    except CartModel.DoesNotExist:
        CartModel.objects.create(
            pname = product.pname,
            price = product.price,
            pcategory = product.pcategory,
            quantity = 1,
            totalprice = product.price,
            host = request.user
        )
    return redirect('cart')

@login_required(login_url='login')
@require_POST
def remove(request, id):
    cartproduct = get_object_or_404(CartModel, pk=id, host=request.user)
    cartproduct.delete()
    return redirect('cart')

@login_required(login_url='login')
@require_POST
def increment(request, id):
    cartproduct = get_object_or_404(CartModel, pk=id, host=request.user)
    cartproduct.quantity += 1
    cartproduct.totalprice += cartproduct.price
    cartproduct.save()
    return redirect('cart')