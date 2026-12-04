from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User


class UserRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('email',)  # Пароли (password1 и password2) UserCreationForm добавит сама

    def save(self, commit=True):
        user = super().save(commit=False)
        # Заполняем username автоматически, так как оно есть в AbstractUser
        user.username = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class UserLoginForm(AuthenticationForm):
    # AuthenticationForm автоматически подхватит USERNAME_FIELD = 'email'
    username = forms.EmailField(
        label='Электронная почта',
        widget=forms.EmailInput(attrs={'autofocus': True})
    )
