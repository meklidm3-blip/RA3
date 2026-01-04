from django import forms
from django.core.validators import RegexValidator


safe_username = RegexValidator(
    regex=r'^[\w.@+-]+$',
    message='Use letters, numbers, and @/./+/-/_ only.',
)

safe_room_name = RegexValidator(
    regex=r'^[\w-]+$',
    message='Use letters, numbers, underscores, or hyphens only.',
)

class UsernameForm(forms.Form):
    username = forms.CharField(
        label='Choose a username',
        max_length=30,
        validators=[safe_username],
        strip=True,
    )

    def clean_username(self):
        cleaned = self.cleaned_data['username'].strip()
        if not cleaned:
            raise forms.ValidationError('Username cannot be empty.')
        return cleaned


class EnvironmentForm(forms.Form):
    name = forms.CharField(
        label='Environment name',
        max_length=50,
        validators=[safe_room_name],
        strip=True,
    )

    def clean_name(self):
        cleaned = self.cleaned_data['name'].strip().lower()
        if not cleaned:
            raise forms.ValidationError('Environment name cannot be empty.')
        return cleaned
