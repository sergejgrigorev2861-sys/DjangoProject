from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.core.mail import send_mail
from django.urls import reverse_lazy
from .forms import UserRegisterForm, UserLoginForm
from django.views.generic import CreateView


class RegisterView(CreateView):
    form_class = UserRegisterForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('catalog:index')

    def form_valid(self, form):
        response = super().form_valid(form)
        user = form.save()
        login(self.request, user)  # Автоматический вход после регистрации

        # Отправка приветственного письма
        send_mail(
            subject='Добро пожаловать в Skystore!',
            message=f'Здравствуйте, {user.username}! Спасибо за регистрацию на нашем сайте.',
            from_email='noreply@skystore.com',
            recipient_list=[user.email],
            fail_silently=False,
        )
        return response


class CustomLoginView(LoginView):
    form_class = UserLoginForm
    template_name = 'users/login.html'
    success_url = reverse_lazy('catalog:index')
    