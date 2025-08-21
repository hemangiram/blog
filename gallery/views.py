from django.shortcuts import render
from django.shortcuts import render
from .models import Product
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm  
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from .models import CustomUser
from django.contrib import messages

@login_required
def product_list(request):
    products = Product.objects.all()

    # Searching
    query = request.GET.get('q')
    if query:
        products = products.filter(name__icontains=query)

    # Filtering by category
    category = request.GET.get('category')
    if category and category != "all":
        products = products.filter(category=category)

    return render(request, 'index.html', {
        'products': products,
        'query': query,
        'category': category,
    })
def product_detail(request, pk):
    product = Product.objects.get(pk=pk)
    return render(request, 'index2.html', {'product': product})


def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully.')
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'edit.html', {'form': form})

def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully.')
        return redirect('product_list')
    return render(request, 'delete.html', {'product': product})

def add_product(request ):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        messages.success(request, 'Your blog add  was successful!')
        print("Form data:", form.data)
        print("Files data:", request.FILES)

        if form.is_valid():
            print("Form is valid")
            form.save()
            print("Product added successfully")
            print("Redirecting to product list")
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'addnew.html', {'form': form})
   

def home(request):
    return HttpResponse('Hello, World!')


def login_view(request):
    if request.method == 'POST':
        print("Login form submitted")
        print("Request data:", request.POST)
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            print("User authenticated successfully")
            print("User:", user)
            print("Logging in user")

            if user.is_authenticated:
                print("User is authenticated")
                login(request, user)
                print("User logged in successfully")

                if hasattr(user, 'role'):
                    if user.role == 'admin':
                        return redirect('admin:index')  # Redirect to admin dashboard
                    elif user.role == 'blogger':
                        return redirect('product_list')  # Redirect to blogger dashboard
                    else:
                        return redirect('product_list')  # Redirect to user profile or product list
                else:
                    return redirect('product_list')  # Default redirect if no role is set
        else:
            print("Form is invalid")
            return render(request, 'login.html', {'form': form})
    else:
        form = AuthenticationForm()
        return render(request, 'login.html', {'form': form})


def logout_view(request):
    logout(request)
    print("User logged out successfully")
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')  # Redirect to login page after logout 

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role', 'user')
        if username and password:
            user = CustomUser.objects.create_user(username=username, password=password, role=role)
            user.save()
            print("User registered successfully")
            return redirect('login')
    
        return redirect('login')  
    return render(request, 'register.html')  