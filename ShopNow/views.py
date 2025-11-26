from .models import Category,Product,Cart,CartItem
from django.shortcuts import render, redirect,get_object_or_404
from .models import User
from .forms import RegisterForm
from django.contrib import messages
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
# Create your views here.
def app(request):
    return render(request,'home.html')

def category(request):
    a=Category.objects.all()
    return render(request,'category.html',{'category':a})

def product(request,id):
    a=Category.objects.get(id=id)
    product=Product.objects.filter(product_category__id = id)
    return render(request,'product.html',{'p':product,'g':a})

def product1(request,id):
    pro=Product.objects.get(id=id)
    return render(request,'pro.html',{'dress':pro})


def register_user(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])  # Hash password
            user.save()
            return redirect('login')

    else:
        form = RegisterForm()
    
    return render(request, 'register.html', {'form': form})


def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')

def logout_user(request):
    logout(request)
    return redirect('login')

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    # Get or create active cart
    cart, created = Cart.objects.get_or_create(
        user=request.user,
        status="active"
    )

    # Get or create cart item
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'price':product.product_price}
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect("cart_detail")

@login_required
def cart_detail(request):
    cart = Cart.objects.filter(user=request.user, status="active").first()
    if not cart:
        cart_items = []
        total = 0
    else:
        cart_items = cart.cart_items.all()
        total = cart.total

    return render(request, "cart.html", {
        "cart_items": cart_items,
        "total": total
    })

@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()
    return redirect("cart_detail")