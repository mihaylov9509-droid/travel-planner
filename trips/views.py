from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from .models import Trip
from .forms import (
    TripCreateForm,
    TripEditForm,
    TripDeleteForm,
)


class TripListView(ListView):
    model = Trip
    template_name = 'trips/list.html'
    context_object_name = 'trips'


class TripDetailView(DetailView):
    model = Trip
    template_name = 'trips/detail.html'


class TripCreateView(CreateView):
    model = Trip
    form_class = TripCreateForm
    template_name = 'trips/create.html'
    success_url = reverse_lazy('trip-list')


class TripUpdateView(UpdateView):
    model = Trip
    form_class = TripEditForm
    template_name = 'trips/edit.html'
    success_url = reverse_lazy('trip-list')


class TripDeleteView(DeleteView):
    model = Trip
    form_class = TripDeleteForm
    template_name = 'trips/delete.html'
    success_url = reverse_lazy('trip-list')