# from django.contrib.auth.models import (
#     AbstractBaseUser, BaseUserManager, PermissionsMixin
# )
from django.shortcuts import render, redirect
from .models import Key, Lock
from datetime import date
from django.http import HttpResponse
from .forms import KeyForm, LockForm, DateForm


# Create your views here.

def index(request):
#     class Lock(models.Model):
#     name = models.CharField(max_length=20)

# class Key(models.Model):
#     lock = models.OneToOneField(Lock, on_delete= models.CASCADE, primary_key=True)
#     color = models.CharField(max_length=20)
#     data = models.DateTimeField(auto_now_add=True)
    if request.method == "POST":
        lock_form = LockForm(request.POST)
        key_form = KeyForm(request.POST)
        date_form = DateForm(request.POST)
        

        if lock_form.is_valid() and key_form.is_valid() and date_form.is_valid():
            lock = lock_form.save()
            key = key_form.save(commit=False)
            key.lock = lock
            key.data = date_form.cleaned_data['date']
            key.save()
            return redirect('/')
    else:
        lock_form = LockForm()
        key_form = KeyForm()
        date_form = DateForm()


    # lock_obj = Lock.objects.create(name="первый замок")
    # key = Key.objects.create(lock=lock_obj, color="Зеленький, первый ключ")

    # key.lock.name = "Переименовал замок"
    # key.lock.save()


    # key.lock.delete()

    # print(f'Имя замка:{key.lock.name},Замок:{key.color}, Дата:{key.data}'), 

    # ilya = Lock.objects.create(name="Замок Илья")
    # ilya_lock = Key.objects.create(lock=ilya, color="Белый")
    # ilya_lock.save()

    keys = Key.objects.all()
    locks = Lock.objects.all()

    context = {
          "keys": keys,
          "locks": locks,
          "lock_form": lock_form,
          "key_form": key_form,
          "date_form": date_form,
      }
    return render (request, 'index.html', context)


# def create(request):
#     NewUser()
#     if request.method == "POST":
#         acc = Account()
#         acc.name = request.POST.get("name")
#         acc.login = request.POST.get("login")
#         acc.password = request.POST.get("password")
#         acc.save()
#         user = User.objects.filter(id__in=user_ids)
#         acc.user.set(user, through_defaults={"login": login, "password":password})
#         return HttpResponse('/')
#     user = User.objects.all()
#     return render(request, 'create.html',{'user':user})

# def NewUser():
#     if User.objects.all().count() == 0:
#         User.objects.create(name="Robert")
#         User.objects.create(name="Marta")
#         User.objects.create(name="Ilya")


# def index(request):
#     user = User.objects.create_user(username='Ilya', password='12345', email='skywo@maol.ru')
#     User.objects.create_superuser('admin', 'admin@mail.ru', 'admin')
#     return HttpResponse("/")


