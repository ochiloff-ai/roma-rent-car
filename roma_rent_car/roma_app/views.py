from django.shortcuts import get_object_or_404, render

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
    return render(request, 'car_detail.html', {'car': car})
