from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from decimal import Decimal


class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_model_creation(self):
        calculation = Calculation.objects.create(
            input1=Decimal('5.0000000000'),
            input2=Decimal('3.0000000000'),
            operation='+'
        )
        self.assertEqual(calculation.input1, Decimal('5.0000000000'))
        self.assertEqual(calculation.input2, Decimal('3.0000000000'))
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, Decimal('8.0000000000'))
        self.assertIsNone(calculation.error)

    def test_model_validation(self):
        calculation = Calculation(
            input1=Decimal('10.0000000000'),
            input2=Decimal('0.0000000000'),
            operation='/'
        )
        calculation.save()
        self.assertIsNone(calculation.result)
        self.assertEqual(calculation.error, 'Division by zero')

    def test_model_methods(self):
        calculation = Calculation(
            input1=Decimal('10.0000000000'),
            input2=Decimal('2.0000000000'),
            operation='/'
        )
        calculation.save()
        self.assertEqual(str(calculation), "10.0000000000 / 2.0000000000 = 5.0000000000")

        calculation_error = Calculation(
            input1=Decimal('10.0000000000'),
            input2=Decimal('0.0000000000'),
            operation='/'
        )
        calculation_error.save()
        self.assertEqual(str(calculation_error), "10.0000000000 / 0.0000000000 = Error")