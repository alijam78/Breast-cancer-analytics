
from django.db import models


class PatientRecord(models.Model):

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    RESULT_CHOICES = [
        ('Benign', 'Benign'),
        ('Malignant', 'Malignant'),
    ]

    # Patient information
    patient_name = models.CharField(max_length=150)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)

    # Tumour measurements
    radius = models.FloatField()
    texture = models.FloatField()
    perimeter = models.FloatField()
    area = models.FloatField()
    smoothness = models.FloatField()
    compactness = models.FloatField()
    concavity = models.FloatField()
    concave_points = models.FloatField()
    symmetry = models.FloatField()
    fractal_dimension = models.FloatField()

    # Prediction result
    result = models.CharField(max_length=10, choices=RESULT_CHOICES)

    # Date and time
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.patient_name} - {self.result}"


class Project(models.Model):

    STATUS_CHOICES = [
        ('Planning', 'Planning'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
        ('On Hold', 'On Hold'),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Planning'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name
