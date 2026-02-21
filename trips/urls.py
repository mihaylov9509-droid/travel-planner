from django.urls import path
from .views import (
    TripListView,
    TripDetailView,
    TripCreateView,
    TripUpdateView,
    TripDeleteView,
)

urlpatterns = [
    path('', TripListView.as_view(), name='trip-list'),
    path('create/', TripCreateView.as_view(), name='trip-create'),
    path('<int:pk>/edit/', TripUpdateView.as_view(), name='trip-edit'),
    path('<int:pk>/delete/', TripDeleteView.as_view(), name='trip-delete'),
    path('<int:pk>/', TripDetailView.as_view(), name='trip-detail'),
]