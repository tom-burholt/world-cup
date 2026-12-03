from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from rest_framework.routers import DefaultRouter
from football import views

router = DefaultRouter()

router.register(r'player', views.PlayerViewSet, basename='player')
router.register(r'club_team', views.ClubViewSet)

urlpatterns = [
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    path('admin/', admin.site.urls),
    path('api/', include(router.urls))
]