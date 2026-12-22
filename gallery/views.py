
from django.shortcuts import render
from .models import GalleryImage


def gallery_page(request):
    images = GalleryImage.objects.filter(
        is_active=True
    )

    return render(request, 'gallery/gallery.html', {
        'images': images
    })
