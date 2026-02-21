from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView
from .models import Destination
from .forms import DestinationCreateForm, DestinationEditForm, DestinationDeleteForm
from django.views.generic import UpdateView, DeleteView

class DestinationListView(ListView):
    model = Destination
    template_name = 'destinations/list.html'
    context_object_name = 'destinations'


class DestinationDetailView(DetailView):
    model = Destination
    template_name = 'destinations/detail.html'


class DestinationCreateView(CreateView):
    model = Destination
    form_class = DestinationCreateForm
    template_name = 'destinations/create.html'
    success_url = reverse_lazy('destination-list')


class DestinationUpdateView(UpdateView):
    model = Destination
    form_class = DestinationEditForm
    template_name = 'destinations/edit.html'
    success_url = reverse_lazy('destination-list')


class DestinationDeleteView(DeleteView):
    model = Destination
    form_class = DestinationDeleteForm
    template_name = 'destinations/delete.html'
    success_url = reverse_lazy('destination-list')