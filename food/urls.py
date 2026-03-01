from django.contrib import admin
from django.urls import path

from food import views

app_name = "food"
urlpatterns = [
    path("", views.index, name="index"),
    path("display/", views.display, name="display"),
    path("display/<int:id>/", views.displaysingle, name="displaysingle"),



    path("edit/<int:id>/", views.editsingle, name="editsingle"),
    path("delete/<int:id>/", views.delete, name="delete"),
    
]