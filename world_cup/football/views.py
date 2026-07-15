from rest_framework import viewsets
from .models import player, club_team
from .serializers import PlayerSerializer, ClubSerializer


class PlayerViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = PlayerSerializer

    def get_queryset(self):
        queryset = player.objects.select_related('club').all()
        nationality = self.request.query_params.get('nationality')
        if nationality:
            queryset = queryset.filter(nationality=nationality)
        return queryset


class ClubViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = club_team.objects.all()
    serializer_class = ClubSerializer