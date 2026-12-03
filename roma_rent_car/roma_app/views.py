from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookingForm
from .models import Car


def home(request):
    cars = Car.objects.filter(available=True)

    # filter by category, for example /?category=suv
    selected_category = request.GET.get('category', '')
    valid_categories = [key for key, label in Car.CATEGORY_CHOICES]
    if selected_category in valid_categories:
        cars = cars.filter(category=selected_category)
    else:
        selected_category = ''

    context = {
        'cars': cars,
        'selected_category': selected_category,
    }
    return render(request, 'index.html', context)


def car_detail(request, car_id):
    car = get_object_or_404(Car, id=car_id)

    if request.method == 'POST' and car.available:
        form = BookingForm(request.POST, car=car)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.car = car
            booking.total_price = booking.days() * car.price_per_day
            booking.save()
            messages.success(
                request,
                f'Thank you, {booking.full_name}! {car.name} is booked for {booking.days()} days. '
                f'Total: ${booking.total_price}.'
            )
            return redirect('car_detail', car_id=car.id)
    else:
        form = BookingForm(car=car)

    return render(request, 'car_detail.html', {'car': car, 'form': form})
