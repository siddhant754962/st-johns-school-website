
from django import forms
from .models import AdmissionEnquiry
import re


class AdmissionEnquiryForm(forms.ModelForm):

    class Meta:
        model = AdmissionEnquiry
        fields = [
            'student_name',
            'parent_name',
            'phone',
            'class_applying',
            'message',
        ]

        widgets = {
            'student_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter student full name'
            }),

            'parent_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter parent name'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '10-digit mobile number',
                'maxlength': '15'
            }),

            'class_applying': forms.Select(attrs={
                'class': 'form-select'
            }),

            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Any additional information...',
                'rows': 4
            }),
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone']

        # Remove spaces and hyphens
        phone = re.sub(r'[\s-]', '', phone)

        # Remove +91 or 91 prefix
        if phone.startswith('+91'):
            phone = phone[3:]
        elif phone.startswith('91') and len(phone) == 12:
            phone = phone[2:]

        # Validate Indian mobile number
        if not re.fullmatch(r'[6-9]\d{9}', phone):
            raise forms.ValidationError(
                'Please enter a valid 10-digit Indian mobile number.'
            )

        return phone
