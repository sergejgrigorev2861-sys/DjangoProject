from django.views.generic import ListView, DetailView, TemplateView, CreateView, UpdateView, DeleteView
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from .models import Product, ContactMessage
from .forms import ProductForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from .services import get_products_by_category
from django.core.cache import cache

# 1. Главная страница (список товаров) - ListView
class ProductListView(ListView):
    model = Product
    template_name = 'catalog/home.html'
    context_object_name = 'products'

    def get_queryset(self):
        # Пытаемся получить список продуктов из кеша
        products = cache.get('products_list')
        if products is None:
            # Если в кеше нет, делаем запрос к БД
            products = Product.objects.all()
            # Сохраняем в кеш на 15 минут
            cache.set('products_list', products, 60 * 15)
        return products

# 2. Страница контактов - TemplateView
class ContactsView(TemplateView):
    template_name = 'catalog/contacts.html'

# 3. Страница товара - DetailView
class ProductDetailView(DetailView):
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'

    def get_object(self, queryset=None):
        product_id = self.kwargs.get('pk')
        cache_key = f'product_detail_{product_id}'
        product = cache.get(cache_key)
        if product is None:
            product = super().get_object(queryset)
            cache.set(cache_key, product, 60 * 15) # Кеш на 15 минут
        return product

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

class CategoryProductsView(ListView):
    model = Product
    template_name = 'catalog/category_products.html'
    context_object_name = 'products'

    def get_queryset(self):
        category_id = self.kwargs.get('category_id')
        cache_key = f'category_{category_id}'
        products = cache.get(cache_key)
        if products is None:
            products = get_products_by_category(category_id)
            cache.set(cache_key, products, 60 * 15)  # TTL 15 минут
        return products

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category_id'] = self.kwargs.get('category_id')
        return context
