from django.contrib import admin

from .models import Suggestion, User, Vote

admin.site.register(Suggestion)
admin.site.register(User)
admin.site.register(Vote)
