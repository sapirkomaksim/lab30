from django import forms
from .models import Medicine

class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = ['name', 'batch', 'expiry_date', 'quantity']
        # Робимо форму трохи красивішою для HTML
        widgets = {
            'expiry_date': forms.DateInput(attrs={'type': 'date'}),
        }