from rest_framework import viewsets, status, generics
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Event, RSVP, Review
from .serializers import EventSerializer, RSVPSerializer, ReviewSerializer
from .permissions import IsOrganizer, IsInvitedOrPublic

class EventViewSet(viewsets.ModelViewSet):
    queryset=Event.objects.all()
    serializer_class=EventSerializer
    permission_classes=[IsAuthenticated]

    filter_backends=[DjangoFilterBackend]
    filterset_fields=['location','organizer__username','title']

    def get_permissions(self):
        if self.action in ['update','partial_update','destroy']:
            return [IsAuthenticated(), IsOrganizer()]
        if self.action in ['retrieve']:
            return [IsAuthenticated(), IsInvitedOrPublic()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)

class RSVPCreateView(generics.CreateAPIView):
    serializer_class=RSVPSerializer
    permission_classes=[IsAuthenticated]
    def perform_create(self, serializer):
        event_id=self.kwargs['event_id']
        serializer.save(user=self.request.user, event_id=event_id)

class RSVPUpdateView(generics.UpdateAPIView):
    queryset=RSVP.objects.all()
    serializer_class=RSVPSerializer
    permission_classes=[IsAuthenticated]

class ReviewListCreateView(generics.ListCreateAPIView):
    serializer_class=ReviewSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Review.objects.filter(event_id=self.kwargs['event_id'])

    def perform_create(self, serializer):
        serializer.save(user=self.request.user, event_id=self.kwargs['event_id'])
