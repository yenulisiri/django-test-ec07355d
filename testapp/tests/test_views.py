from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
from decimal import Decimal
import json


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)

    def test_get_endpoint(self):
        Calculation.objects.create(input1=Decimal('5.0'), input2=Decimal('3.0'), operation='+')
        url = reverse('calculation-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(Decimal(response.data[0]['input1']), Decimal('5.0000000000'))
        self.assertEqual(Decimal(response.data[0]['input2']), Decimal('3.0000000000'))
        self.assertEqual(response.data[0]['operation'], '+')
        self.assertEqual(Decimal(response.data[0]['result']), Decimal('8.0000000000'))
        self.assertIsNone(response.data[0]['error'])

    def test_post_endpoint_success(self):
        url = reverse('calculation-list')
        data = {
            'input1': '5.0',
            'input2': '3.0',
            'operation': '+'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.input1, Decimal('5.0000000000'))
        self.assertEqual(calculation.input2, Decimal('3.0000000000'))
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, Decimal('8.0000000000'))
        self.assertIsNone(calculation.error)
        self.assertEqual(Decimal(response.data['result']), Decimal('8.0000000000'))

    def test_post_endpoint_failure(self):
        url = reverse('calculation-list')
        data = {
            'input1': 'abc',
            'input2': 'def',
            'operation': '+'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_get_detail_endpoint(self):
        calculation = Calculation.objects.create(input1=Decimal('5.0'), input2=Decimal('3.0'), operation='+')
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Decimal(response.data['input1']), Decimal('5.0000000000'))
        self.assertEqual(Decimal(response.data['input2']), Decimal('3.0000000000'))
        self.assertEqual(response.data['operation'], '+')
        self.assertEqual(Decimal(response.data['result']), Decimal('8.0000000000'))
        self.assertIsNone(response.data['error'])

    def test_put_detail_endpoint(self):
        calculation = Calculation.objects.create(input1=Decimal('5.0'), input2=Decimal('3.0'), operation='+')
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {
            'input1': '10.0',
            'input2': '2.0',
            'operation': '/'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        calculation.refresh_from_db()
        self.assertEqual(calculation.input1, Decimal('10.0000000000'))
        self.assertEqual(calculation.input2, Decimal('2.0000000000'))
        self.assertEqual(calculation.operation, '/')
        self.assertEqual(calculation.result, Decimal('5.0000000000'))
        self.assertIsNone(calculation.error)
        self.assertEqual(Decimal(response.data['result']), Decimal('5.0000000000'))

    def test_delete_detail_endpoint(self):
        calculation = Calculation.objects.create(input1=Decimal('5.0'), input2=Decimal('3.0'), operation='+')
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)