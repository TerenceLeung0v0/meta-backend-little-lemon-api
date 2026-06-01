from django.test import TestCase

# Create your tests here.
from django.contrib.auth.models import User, Group
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from .models import Booking

class BookingAPITests(APITestCase):
    def setUp(self):
        self.manager_group = Group.objects.create(name='Manager')
        
        self.customer = User.objects.create_user(username='customerA', password='password')
        self.staff = User.objects.create_user(username='staffA', password='password', is_staff=True)
        self.staff.groups.add(self.manager_group)
        
        self.booking1 = Booking.objects.create(user=self.customer, display_name='CustA', reservation_date='2026-06-01', reservation_slot=10)
        self.booking2 = Booking.objects.create(user=self.staff, display_name='StaffA', reservation_date='2026-06-01', reservation_slot=11)
        
        self.url = reverse('api-bookings')

    def test_customer_can_only_see_own_bookings(self):
        self.client.force_authenticate(user=self.customer)
        response = self.client.get(self.url + '?date=2026-06-01')
        
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['display_name'], 'CustA')

    def test_staff_can_see_all_bookings(self):
        self.client.force_authenticate(user=self.staff)
        response = self.client.get(self.url + '?date=2026-06-01')
        
        self.assertEqual(len(response.data), 2)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
