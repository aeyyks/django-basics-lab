from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    # Указав unique=True, мы запрещаем дубликаты в базе данных —
    # это обязательное требование Django для поля, по которому происходит вход.
    email = models.EmailField(unique=True, verbose_name='Электронная почта')
    avatar = models.ImageField(
        upload_to='users/avatars/',
        blank=True,
        null=True,
        verbose_name='Аватар'
    )
    phone = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        verbose_name='Номер телефона'
    )
    country = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name='Страна'
    )

    # «Теперь главным логином при аутентификации
    # (в форме входа, в админке, в методе authenticate())
    # считается поле email, а не username»
    USERNAME_FIELD = 'email'
    # Это список полей, которые консоль будет дополнительно спрашивать
    # при создании суперпользователя
    # через команду python manage.py createsuperuser (помимо USERNAME_FIELD и пароля).
    REQUIRED_FIELDS = ['username']

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return self.email
