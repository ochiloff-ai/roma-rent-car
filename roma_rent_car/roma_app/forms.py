from datetime import date

from django import forms

from .models import Booking


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['full_name', 'phone', 'start_date', 'end_date']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, car=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.car = car

    def clean(self):
        cleaned_data = super().clean()
        start = cleaned_data.get('start_date')
        end = cleaned_data.get('end_date')

        if not start or not end:
            return cleaned_data

        if start < date.today():
            raise forms.ValidationError('Start date cannot be in the past.')

        if end <= start:
            raise forms.ValidationError('End date must be after the start date.')

        # two bookings overlap if one starts before the other ends
        busy = Booking.objects.filter(car=self.car, start_date__lt=end, end_date__gt=start)
        if busy.exists():
            raise forms.ValidationError('Sorry, this car is already booked for these dates.')

        return cleaned_data
