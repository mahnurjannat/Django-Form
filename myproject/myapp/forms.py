from django import forms
from .models import *

class InformationForm(forms.ModelForm):

    class Meta:
        model=InformationModel
        fields='__all__'

class departmentform(forms.ModelForm):
    class Meta:
        model=DepartmentModel
        fields='__all__'