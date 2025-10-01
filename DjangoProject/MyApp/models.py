from django.contrib.auth.models import (
    AbstractBaseUser, BaseUserManager, PermissionsMixin
)
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import User
from django.conf import settings


# Create your models here.

class Lock(models.Model):
    name = models.CharField(max_length=20)

class Key(models.Model):
    lock = models.OneToOneField(Lock, on_delete= models.CASCADE, primary_key=True)
    color = models.CharField(max_length=20)
    data = models.DateTimeField(auto_now_add=True)

class Color(models.Model):
    name = models.CharField(max_length=50)



#####################################################
# class CustomUserManager(BaseUserManager):
#     def create_user(self, email, password=None):
#         if not email:
#             raise ValueError('Users must have an email address')
        
#         user = self.model(
#             email=self.normalize_email(email),
#         )
        
#         user.set_password(password)
#         user.save(using=self._db)
        
#         return user
    
#     def create_superuser(self, email, password):
#         user = self.create_user(
#             email=self.normalize_email(email),
#             password=password,
#         )
        
#         user.is_admin = True
#         user.save(using=self._db)
        
#         return user
    

# class CustomUser(AbstractBaseUser):
#     email = models.EmailField(verbose_name='email address', max_length=255, unique=True)
#     first_name = models.CharField(max_length=30, blank=True)
#     last_name = models.CharField(max_length=30, blank=True)
#     is_active = models.BooleanField(default=True)
#     is_admin = models.BooleanField(default=False)
    
#     objects = CustomUserManager()
    
#     USERNAME_FIELD = 'email'
    
#     def __str__(self):
#         return self.email
    
#     def has_perm(self, perm, obj=None):
#         return True
    
#     def has_module_perms(self, app_label):
#         return True
    
#     @property
#     def is_staff(self):
#         return self.is_admin
#######################################

# class User(models.Model):
#     username = models.OneToOneField(User, on_delete=models.CASCADE)
#     password = models.CharField(max_length=30)
#     first_name = models.CharField(max_length=30)
#     last_name = models.CharField(max_length=30)
#     email = models.EmailField(max_length=20)
#     is_staff = models.BooleanField()
#     is_active = models.BooleanField()
#     is_superuser = models.BooleanField()
#     last_login = models.DateTimeField()
#     date_joined = models.DateTimeField(default=)

# class Profile(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     phone = models.IntegerField(max_length=15, blank=True)

# | Поле                      | Описание                                                  | Тип                        |
# |----------------------------|------------------------------------------------------------|------------------------------|
# | `username`                | Имя пользователя (уникальное)                              | `CharField`                |
# | `password`                | Хэшированный пароль                                          | `CharField`                |
# | `first_name`              | Имя пользователя                                              | `CharField`                |
# | `last_name`               | Фамилия пользователя                                           | `CharField`                |
# | `email`                   | Электронная почта                                              | `EmailField`               |
# | `is_staff`                | Можно ли входить в административную панель                     | `BooleanField`             |
# | `is_active`               | Активен ли пользователь (может быть отключен)                  | `BooleanField`             |
# | `is_superuser`            | Администратор с полными правами                              | `BooleanField`             |
# | `last_login`              | Время последнего входа в систему                              | `DateTimeField`            |
# | `date_joined`             | Время регистрации пользователя                              | `DateTimeField`            |