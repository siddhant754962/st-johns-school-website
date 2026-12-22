
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm


def contact_page(request):

    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Thank you! Your message has been submitted successfully.'
            )

            return redirect('contact:contact_page')

    else:
        form = ContactForm()

    return render(request, 'contact/contact.html', {
        'form': form
    })
