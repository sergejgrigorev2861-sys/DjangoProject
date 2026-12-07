from django.views.generic import ListView, DetailView, TemplateView
from django.shortcuts import get_object_or_404
from .models import Product, ContactMessage

# 1. Главная страница (список товаров) - ListView
class ProductListView(ListView):
    model = Product
    template_name = 'catalog/home.html'
    context_object_name = 'products'

# 2. Страница контактов - TemplateView (так как логика формы была в FBV,
# но для простоты перевода на CBV мы используем TemplateView,
# а логику формы можно оставить в отдельном методе или форме Django)
class ContactsView(TemplateView):
    template_name = 'catalog/contacts.html'

# 3. Страница товара - DetailView
class ProductDetailView(DetailView):
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'
