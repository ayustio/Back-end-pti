from django.urls import path
from django.http import HttpResponse
from . import views

def test_view(request):
    return HttpResponse("EVENT URLS TERDETEKSI")

urlpatterns = [
    # endpoint test milikmu (TIDAK DIHAPUS)
    path('test/', test_view),

    # endpoint event list + create
    path('', views.EventListCreateView.as_view(), name='event-list-create'),

    # endpoint event detail + update + delete
    path('<int:pk>/', views.EventRetrieveUpdateDeleteView.as_view(), name='event-detail'),

    
]
