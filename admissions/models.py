
from django.db import models


class AdmissionEnquiry(models.Model):

    CLASS_CHOICES = [
        ('1', 'Class 1'),
        ('2', 'Class 2'),
        ('3', 'Class 3'),
        ('4', 'Class 4'),
        ('5', 'Class 5'),
        ('6', 'Class 6'),
        ('7', 'Class 7'),
        ('8', 'Class 8'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('contacted', 'Contacted'),
        ('admitted', 'Admitted'),
        ('rejected', 'Rejected'),
    ]

    student_name = models.CharField(max_length=150)

    parent_name = models.CharField(max_length=150)

    phone = models.CharField(max_length=15)

    class_applying = models.CharField(
        max_length=2,
        choices=CLASS_CHOICES
    )

    message = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} - Class {self.class_applying}"

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Admission Enquiry'
        verbose_name_plural = 'Admission Enquiries'
