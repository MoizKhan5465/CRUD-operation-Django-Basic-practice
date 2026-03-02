from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout
from .models import Food
from django.contrib.auth.decorators import login_required

@login_required
def index(request):
    print(request.user.is_authenticated)
    if request.method=="POST":
        name=request.POST.get("name")
        description=request.POST.get("description")
        price=request.POST.get("price")

        if name and description and price:
            Food.objects.create(name=name, description=description, price=price)
            return redirect("food:index")
        
    context={
        "foods":Food.objects.all()
    }
    return render(request, "food/index.html", context)
@login_required
def display(request):
    food=Food.objects.all()
    context={
        "foods":food
    }

    return render(request, "food/display.html", context)

@login_required
def displaysingle(request,id):
    food=Food.objects.filter(id=id).first()
    context={
        "food":food
    }
    return render(request, "food/displaysingle.html", context)

@login_required
def editsingle(request,id):
    food=Food.objects.filter(id=id).first()
    if request.method == "POST":
        food.name = request.POST.get("name")
        food.description = request.POST.get("description")
        food.price = request.POST.get("price")
        food.save()

        return redirect("food:display")

    return render(request, "food/edit.html", {"food": food})
@login_required   
def delete(request, id):
    food = get_object_or_404(Food, id=id)

    if request.method == "GET":
        food.delete()
        return redirect("food:display")

    return redirect("food:display")


def login(request):
    if request.method == "POST":
        username=request.POST.get("username")
        password=request.POST.get("password")

        user=user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect("food:index")
           
        else:
            return render(request, "food/login.html",{"error":"Invalid username or password"})
    
    return render(request, "food/login.html")


def logoutt(request):
    logout(request)
    return redirect("food:login")
    


    

def register(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name", "")
        last_name  = request.POST.get("last_name", "")
        username   = request.POST.get("username")
        email      = request.POST.get("email")
        password1  = request.POST.get("password1")
        password2  = request.POST.get("password2")
        check=User.objects.filter(username=username).exists()
        if check:
            return render(request, "food/register.html", {"error": "Username already taken"})

        if password1 == password2:
            if User.objects.filter(username=username).exists():
                return render(request, "food/register.html", {"error": "Username already taken"})
            
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
                first_name=first_name,   # ← pass directly, no need for separate save()
                last_name=last_name
            )
            return redirect("food:login")
        else:
            return render(request, "food/register.html", {"error": "Passwords do not match"})

    return render(request, "food/register.html")