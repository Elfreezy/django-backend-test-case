from django.urls import path
from .views import FoodCategoriesView

urlpatterns = [
    path("foods/", FoodCategoriesView.as_view(), name="foods"),
]
