from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import MeetingRequestForm
from .models import Availability


def contact_view(request):
    if request.method == "POST":
        form = MeetingRequestForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Thanks! Your message has been sent - I'll get back to you soon.",
            )
            return redirect("meetings:contact")
    else:
        form = MeetingRequestForm()

    availability = Availability.objects.all()
    context = {
        "form": form,
        "availability": availability,
        "active_tab": "contact",
    }
    return render(request, "meetings/contact.html", context)
