from django.urls import path
from . import views

urlpatterns = [
   path('', views.homepage),
   path('auth/signup/', views.SignUpView.as_view()),

   path('trips/', views.TripListView.as_view()),
   path('trips/<int:pk>/', views.TripDetailView.as_view()),
   path('trips/create/', views.TripCreateView.as_view()),
   path('trips/<int:pk>/update/', views.TripUpdateView.as_view()),
   path('trips/<int:pk>/delete/', views.TripDeleteView.as_view()),

   path('trips/<int:trip_id>/activities/create/', views.ActivityCreateView.as_view()),
   path('activities/<int:pk>/update/', views.ActivityUpdateView.as_view()),
   path('activities/<int:pk>/delete/', views.ActivityDeleteView.as_view()),
]
