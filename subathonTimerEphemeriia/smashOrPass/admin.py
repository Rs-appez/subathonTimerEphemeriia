from django.contrib import admin

from .models import Suggestion, User, Vote


@admin.register(Suggestion)
class SuggestionAdmin(admin.ModelAdmin):
    list_display = ("__str__", "active", "already_used")
    list_filter = ("active", "already_used")
    actions = ["reset_status"]

    @admin.action(description="Reset active and already used")
    def reset_status(self, request, queryset):
        updated = queryset.update(active=False, already_used=False)
        self.message_user(request, f"{updated} suggestion(s) reset.")


admin.site.register(User)
admin.site.register(Vote)
