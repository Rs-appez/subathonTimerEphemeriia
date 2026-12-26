from django.contrib.auth.decorators import user_passes_test
from django.db import transaction
from django.db.models import Count, Q
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from utils.permissions import is_streamer

from .models import Suggestion, User, Vote


@user_passes_test(is_streamer)
def start(request):
    return render(request, "smashOrPass/start.html")


def get_current_suggestion():
    with transaction.atomic():
        suggestion = Suggestion.objects.filter(active=True).first()
        if suggestion:
            return suggestion

        suggestion = Suggestion.objects.filter(already_used=False).order_by("?").first()
        if suggestion:
            suggestion.active = True
            suggestion.already_used = True
            suggestion.save(update_fields=["active", "already_used"])
        return suggestion


@user_passes_test(is_streamer)
def smash_or_pass(request):
    return render(
        request,
        "smashOrPass/smash_or_pass.html",
        {
            "suggestion": get_current_suggestion(),
        },
    )


@user_passes_test(is_streamer)
@require_POST
def next_suggestion(request):
    Suggestion.objects.filter(active=True).update(active=False)
    return redirect("smash_or_pass")


@user_passes_test(is_streamer)
@require_POST
def vote(request, pk):
    choice = request.POST.get("choice")
    if choice not in ("smash", "pass"):
        return HttpResponseBadRequest("Invalid choice")

    with transaction.atomic():
        # Only the first click on an active suggestion counts
        if Suggestion.objects.filter(pk=pk, active=True).update(active=False):
            user, _ = User.objects.get_or_create(twitch_id=f"site:{request.user.pk}")
            Vote.objects.update_or_create(
                user=user,
                suggestion_id=pk,
                defaults={"smash_or_pass": choice == "smash"},
            )

    return redirect("smash_or_pass_result", pk=pk)


def get_closed_suggestion(pk):
    return get_object_or_404(Suggestion, pk=pk, active=False, already_used=True)


@user_passes_test(is_streamer)
def result(request, pk):
    suggestion = get_closed_suggestion(pk)
    counts = suggestion.votes.aggregate(
        smash=Count("pk", filter=Q(smash_or_pass=True)),
        total=Count("pk"),
    )
    smash, total = counts["smash"], counts["total"]
    smash_percent = round(smash * 100 / total) if total else 0

    return render(
        request,
        "smashOrPass/smash_or_pass.html",
        {
            "suggestion": suggestion,
            "show_result": True,
            "smash_count": smash,
            "pass_count": total - smash,
            "smash_percent": smash_percent,
            "pass_percent": 100 - smash_percent if total else 0,
        },
    )
