from django.views.generic import ListView, DetailView, TemplateView, CreateView, UpdateView, DeleteView
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from .models import Product, ContactMessage
from .forms import ProductForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.contrib.auth.mixins import PermissionRequiredMixin

# 1. Главная страница (список товаров) - ListView
class ProductListView(ListView):
    model = Product
    template_name = 'catalog/home.html'
    context_object_name = 'products'

# 2. Страница контактов - TemplateView
class ContactsView(TemplateView):
    template_name = 'catalog/contacts.html'

# 3. Страница товара - DetailView
class ProductDetailView(DetailView):
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'

# 4. Создание продукта - CreateView
class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('catalog:index')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

# 5. Редактирование продукта - UpdateView
class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('catalog:index')

    def dispatch(self, request, *args, **kwargs):
        product = self.get_object()
        # Если пользователь не владелец и не имеет права can_unpublish_product (модератор)
        if request.user != product.owner and not request.user.has_perm('catalog.can_unpublish_product'):
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)


class ProductDeleteView(LoginRequiredMixin, DeleteView):
    model = Product
    template_name = 'catalog/product_confirm_delete.html'
    success_url = reverse_lazy('catalog:index')

    def dispatch(self, request, *args, **kwargs):
        product = self.get_object()
        # Если пользователь не владелец и не имеет права delete_product (модератор)
        if request.user != product.owner and not request.user.has_perm('catalog.delete_product'):
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)
