from rest_framework.permissions import BasePermission


class CanAccessTwitchAuth(BasePermission):
    def has_permission(self, request, view):
        return request.user.has_perm("oauth.access_twitchauth_api")


class CanAccessStreamlabsAuth(BasePermission):
    def has_permission(self, request, view):
        return request.user.has_perm("oauth.access_streamlabsauth_api")


class CanAccessChatbotAuth(BasePermission):
    def has_permission(self, request, view):
        return request.user.has_perm("oauth.access_chatbot_auth")
