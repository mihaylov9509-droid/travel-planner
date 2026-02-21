from django.contrib import admin
from django.urls import path, include
from common.views import HomeView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', HomeView.as_view(), name='home'),
    path('destinations/', include('destinations.urls')),
    path('trips/', include('trips.urls')),
    path('activities/', include('activities.urls')),
]