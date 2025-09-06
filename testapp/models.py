from django.db import models
from django.contrib.auth.models import User

class Calculation(models.Model):
    input1 = models.DecimalField(max_digits=20, decimal_places=10)
    input2 = models.DecimalField(max_digits=20, decimal_places=10)
    operation = models.CharField(max_length=10, choices=[
        ('+', 'Addition'),
        ('-', 'Subtraction'),
        ('*', 'Multiplication'),
        ('/', 'Division')
    ])
    result = models.DecimalField(max_digits=20, decimal_places=10, null=True, blank=True)
    error = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return f"{self.input1} {self.operation} {self.input2} = {self.result or 'Error'}"

    def save(self, *args, **kwargs):
        try:
            if self.operation == '+':
                self.result = self.input1 + self.input2
            elif self.operation == '-':
                self.result = self.input1 - self.input2
            elif self.operation == '*':
                self.result = self.input1 * self.input2
            elif self.operation == '/':
                if self.input2 == 0:
                    raise ValueError("Division by zero")
                self.result = self.input1 / self.input2
            self.error = None
        except ValueError as e:
            self.result = None
            self.error = str(e)
        super().save(*args, **kwargs)