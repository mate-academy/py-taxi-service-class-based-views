from django.urls import path

from .views import index, CarListView, ManufacturerListView

urlpatterns = [
    path("", index, name="index"),
    path(
        "manufacturers/",
        ManufacturerListView.as_view(),
        name="manufacturer-list",
    ),
    path("cars/", CarListView.as_view(), name="car-list"),
]

app_name = "taxi"
