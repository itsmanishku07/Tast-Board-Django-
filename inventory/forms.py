from django import forms
from .models import Asset

class AssetForm(forms.ModelForm):
    class Meta:
        model = Asset
        fields = ['name', 'category', 'status', 'value', 'assigned_to', 'date_acquired']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Asset Name'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control form-select'
            }),
            'status': forms.Select(attrs={
                'class': 'form-control form-select'
            }),
            'value': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Asset Value (e.g. 1500.00)',
                'step': '0.01'
            }),
            'assigned_to': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Assignee Name (optional)'
            }),
            'date_acquired': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
