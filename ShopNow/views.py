from .models import Category,Product,Cart,Cart_item
from django.shortcuts import render, redirect
from .models import User
from .forms import RegisterForm
from django.contrib import messages
from django.contrib.auth import authenticate, login,logout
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

def add_to_cart(request,id):
    cart=Cart.objects.create()
    return render(request,cart.html,)