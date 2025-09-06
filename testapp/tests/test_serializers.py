from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer
from decimal import Decimal


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data(self):
        data = {
            'input1': '5.0',
            'input2': '3.0',
            'operation': '+'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.input1, Decimal('5.0000000000'))
        self.assertEqual(calculation.input2, Decimal('3.0000000000'))
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, Decimal('8.0000000000'))
        self.assertIsNone(calculation.error)

    def test_serializer_invalid_data(self):
        data = {
            'input1': 'abc',
            'input2': 'def',
            'operation': '+'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

        data = {
            'input1': '5.0',
            'input2': '0.0',
            'operation': '/'
        }

        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid()) # Serializer validates the data format. The save method in the model handles the error.
        calculation = serializer.save()
        self.assertIsNone(calculation.result)
        self.assertEqual(calculation.error, 'Division by zero')