from django import forms
from .models import Enrollment

class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ['user_name', 'user_email']
        widgets = {
            'user_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите ваше имя'}),
            'user_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'user@example.com'}),
        }
        labels = {
            'user_name': 'Ваше имя',
            'user_email': 'Ваш Email',
        }

    def __init__(self, *args, **kwargs):
        self.course = kwargs.pop('course', None)
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()
        if self.course and self.course.is_full:
            raise forms.ValidationError(f"Извините, на курс «{self.course.title}» уже нет свободных мест.")
        return cleaned_data