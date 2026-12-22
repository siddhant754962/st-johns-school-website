
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import AdmissionEnquiryForm


def enquiry(request):
    if request.method == 'POST':
        form = AdmissionEnquiryForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Your admission enquiry has been submitted successfully!'
            )
            return redirect('home')

    else:
        form = AdmissionEnquiryForm()

    return render(request, 'admissions/enquiry.html', {
        'form': form
    })
