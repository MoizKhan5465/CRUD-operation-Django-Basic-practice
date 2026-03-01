from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse

# Create your views here.
from .models import Food
def index(request):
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

def display(request):
    food=Food.objects.all()
    context={
        "foods":food
    }

    return render(request, "food/display.html", context)


def displaysingle(request,id):
    food=Food.objects.filter(id=id).first()
    context={
        "food":food
    }
    return render(request, "food/displaysingle.html", context)


def editsingle(request,id):
    food=Food.objects.filter(id=id).first()
    if request.method == "POST":
        food.name = request.POST.get("name")
        food.description = request.POST.get("description")
        food.price = request.POST.get("price")
        food.save()

        return redirect("food:display")

    return render(request, "food/edit.html", {"food": food})
    
def delete(request, id):
    food = get_object_or_404(Food, id=id)

    if request.method == "GET":
        food.delete()
        return redirect("food:display")

    return redirect("food:display")