
from django.db import models
from cloudinary_storage.storage import RawMediaCloudinaryStorage

class Notice(models.Model):

    CATEGORY_CHOICES = [
        ('admission', 'Admission'),
        ('holiday', 'Holiday'),
        ('exam', 'Examination'),
        ('event', 'School Event'),
        ('general', 'General'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='general'
    )

    image = models.ImageField(
        upload_to="notices/",
        blank=True,
        null=True
    )

    pdf_file = models.FileField(
    upload_to='notices/pdfs/',
    storage=RawMediaCloudinaryStorage(),
    blank=True,
    null=True
)

    expiry_date = models.DateField(
        blank=True,
        null=True,
        help_text="Leave blank if this notice should never expire."
    )

    views = models.PositiveIntegerField(default=0)
    is_important = models.BooleanField(default=False)
    publish_date = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-publish_date']
        verbose_name = 'School Notice'
        verbose_name_plural = 'School Notices'


