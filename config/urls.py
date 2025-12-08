from django.contrib import admin
from django.urls import path, include
from event.views import EventListCreateView, EventRetrieveUpdateDeleteView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/events/', include('event.urls')),
]
