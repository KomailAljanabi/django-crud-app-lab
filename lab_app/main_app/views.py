from django.shortcuts import render, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, ListView, UpdateView, DeleteView, DetailView
from .models import Trip, Activity
from .forms import TripForm, ActivityForm


def homepage(request):
    return render(request, 'homepage.html')


class SignUpView(CreateView):
    template_name = 'registration/signup.html'
    form_class = UserCreationForm
    success_url = '/auth/login/'


class TripListView(LoginRequiredMixin, ListView):
    model = Trip
    template_name = 'all_trips.html'
    context_object_name = 'trips'

    def get_queryset(self):
        return Trip.objects.filter(user=self.request.user)


class TripDetailView(LoginRequiredMixin, DetailView):
    model = Trip
    template_name = 'trip_details.html'
    context_object_name = 'trip'

    def get_queryset(self):
        return Trip.objects.filter(user=self.request.user)


class TripCreateView(LoginRequiredMixin, CreateView):
    model = Trip
    form_class = TripForm
    template_name = 'trip_form.html'
    success_url = '/trips/'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class TripUpdateView(LoginRequiredMixin, UpdateView):
    model = Trip
    form_class = TripForm
    template_name = 'trip_form.html'
    success_url = '/trips/'

    def get_queryset(self):
        return Trip.objects.filter(user=self.request.user)


class TripDeleteView(LoginRequiredMixin, DeleteView):
    model = Trip
    template_name = 'trip_confirm_delete.html'
    success_url = '/trips/'

    def get_queryset(self):
        return Trip.objects.filter(user=self.request.user)


class ActivityCreateView(LoginRequiredMixin, CreateView):
    model = Activity
    form_class = ActivityForm
    template_name = 'activity_form.html'

    def form_valid(self, form):
        form.instance.trip = get_object_or_404(Trip, id=self.kwargs['trip_id'], user=self.request.user)
        return super().form_valid(form)

    def get_success_url(self):
        return f'/trips/{self.object.trip.id}/'


class ActivityUpdateView(LoginRequiredMixin, UpdateView):
    model = Activity
    form_class = ActivityForm
    template_name = 'activity_form.html'

    def get_queryset(self):
        return Activity.objects.filter(trip__user=self.request.user)

    def get_success_url(self):
        return f'/trips/{self.object.trip.id}/'


class ActivityDeleteView(LoginRequiredMixin, DeleteView):
    model = Activity
    template_name = 'activity_confirm_delete.html'

    def get_queryset(self):
        return Activity.objects.filter(trip__user=self.request.user)

    def get_success_url(self):
        return f'/trips/{self.object.trip.id}/'