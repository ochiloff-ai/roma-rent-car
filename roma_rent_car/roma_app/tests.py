from datetime import date, timedelta

from django.test import TestCase
from django.urls import reverse

from .models import Booking, Car


class CarPagesTest(TestCase):
    def setUp(self):
        self.corolla = Car.objects.create(
            name='Toyota Corolla', category='economy', price_per_day=45, description='Economy car'
        )
        self.bmw = Car.objects.create(
            name='BMW X5', category='suv', price_per_day=120, description='Big SUV'
        )
        Car.objects.create(
            name='Hidden Car', category='suv', price_per_day=99, description='Not available', available=False
        )

    def test_home_shows_only_available_cars(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Toyota Corolla')
        self.assertContains(response, 'BMW X5')
        self.assertNotContains(response, 'Hidden Car')

    def test_filter_by_category(self):
        response = self.client.get(reverse('home') + '?category=suv')
        self.assertContains(response, 'BMW X5')
        self.assertNotContains(response, 'Toyota Corolla')

    def test_unknown_category_shows_all(self):
        response = self.client.get(reverse('home') + '?category=boat')
        self.assertContains(response, 'Toyota Corolla')
        self.assertContains(response, 'BMW X5')

    def test_car_detail_page(self):
        response = self.client.get(reverse('car_detail', args=[self.bmw.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Book this car')

    def test_car_detail_404(self):
        response = self.client.get(reverse('car_detail', args=[999]))
        self.assertEqual(response.status_code, 404)


class BookingTest(TestCase):
    def setUp(self):
        self.car = Car.objects.create(
            name='Tesla Model 3', category='electric', price_per_day=130, description='Electric car'
        )
        self.url = reverse('car_detail', args=[self.car.id])
        self.start = date.today() + timedelta(days=5)

    def book(self, start, end, name='Ali Valiyev'):
        data = {'full_name': name, 'phone': '+998901234567', 'start_date': start, 'end_date': end}
        return self.client.post(self.url, data)

    def test_booking_is_saved_with_total_price(self):
        response = self.book(self.start, self.start + timedelta(days=3))
        self.assertRedirects(response, self.url)
        booking = Booking.objects.get()
        self.assertEqual(booking.days(), 3)
        self.assertEqual(booking.total_price, 390)

    def test_end_date_must_be_after_start_date(self):
        response = self.book(self.start, self.start)
        self.assertContains(response, 'End date must be after the start date.')
        self.assertEqual(Booking.objects.count(), 0)

    def test_start_date_cannot_be_in_the_past(self):
        yesterday = date.today() - timedelta(days=1)
        response = self.book(yesterday, yesterday + timedelta(days=2))
        self.assertContains(response, 'Start date cannot be in the past.')

    def test_overlapping_booking_is_rejected(self):
        self.book(self.start, self.start + timedelta(days=3))
        response = self.book(self.start + timedelta(days=2), self.start + timedelta(days=5), name='Second')
        self.assertContains(response, 'already booked')
        self.assertEqual(Booking.objects.count(), 1)

    def test_booking_right_after_another_is_allowed(self):
        self.book(self.start, self.start + timedelta(days=3))
        self.book(self.start + timedelta(days=3), self.start + timedelta(days=4), name='Second')
        self.assertEqual(Booking.objects.count(), 2)
