from rest_framework.permissions import BasePermission

class IsOrganizer(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.organizer == request.user

class IsInvitedOrPublic(BasePermission):
    def has_object_permission(self, request, view, obj):
        if obj.is_public: return True
        return request.user in obj.invited_users.all() or request.user==obj.organizer
