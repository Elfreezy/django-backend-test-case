from django.shortcuts import render

from rest_framework import generics
from django.db.models import Prefetch
from rest_framework.response import Response
from .models import FoodCategory, Food
from .serializers import FoodListSerializer


class FoodCategoriesView(generics.ListAPIView):
    serializer_class = FoodListSerializer

    def get_queryset(self):
        published_foods = Food.objects.filter(is_publish=True)

        prefetch = Prefetch(
            "food",
            queryset=published_foods,
            to_attr="prefetched_foods",
        )

        return (
            FoodCategory.objects.filter(food__in=published_foods)
            .prefetch_related(prefetch)
            .distinct()
        )
