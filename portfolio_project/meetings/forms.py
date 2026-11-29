from django import forms

from .models import Availability, MeetingRequest


class MeetingRequestForm(forms.ModelForm):
    preferred_day = forms.TypedChoiceField(
        choices=[("", "Select a day")] + list(Availability.Day.choices),
        coerce=int,
        required=False,
        empty_value=None,
    )

    class Meta:
        model = MeetingRequest
        fields = ["name", "email", "preferred_day", "preferred_time", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your name"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com"}),
            "preferred_time": forms.TimeInput(attrs={"type": "time"}),
            "message": forms.Textarea(
                attrs={"rows": 5, "placeholder": "What would you like to talk about?"}
            ),
        }
