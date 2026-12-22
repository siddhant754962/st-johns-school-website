
from django.db import models


class GalleryImage(models.Model):

    CATEGORY_CHOICES = [
        ('classroom', 'Classroom'),
        ('events', 'School Events'),
        ('sports', 'Sports'),
        ('cultural', 'Cultural Activities'),
        ('facilities', 'School Facilities'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=150)

    image = models.ImageField(
        upload_to='gallery/'
    )

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='other'
    )

    caption = models.TextField(blank=True)

    is_featured = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Gallery Image'
        verbose_name_plural = 'Gallery Images'
