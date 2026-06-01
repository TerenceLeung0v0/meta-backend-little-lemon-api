from django import forms
from .models import Booking

class BookingForm(forms.Form):
    class Meta:
        model = Booking
        fields = "__all__"