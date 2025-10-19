from django import forms
from .models import Resume

class ResumeForm(forms.ModelForm):
    class Meta:
        model=Resume # The model this form is linked to
        fields=['name','email','phone','education','experience','skills']
        labels={
            'name':'Full Name',
            'email':'Email Address',
            'phone':'Phone Number'
        }