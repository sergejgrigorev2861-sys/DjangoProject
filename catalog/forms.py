from django import forms
from .models import Product

# Список запрещенных слов (константа)
FORBIDDEN_WORDS = [
    'казино', 'криптовалюта', 'крипта', 'биржа', 'дешево',
    'бесплатно', 'обман', 'полиция', 'радар'
]

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'image', 'category', 'price']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Стилизация: у всех полей уже есть классы через widgets,
        # но можно добавить общую проверку для чекбоксов (если появятся)

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if name:
            for word in FORBIDDEN_WORDS:
                if word in name.lower():
                    raise forms.ValidationError(f'Слово "{word}" запрещено в названии.')
        return name

    def clean_description(self):
        description = self.cleaned_data.get('description')
        if description:
            for word in FORBIDDEN_WORDS:
                if word in description.lower():
                    raise forms.ValidationError(f'Слово "{word}" запрещено в описании.')
        return description

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price < 0:
            raise forms.ValidationError('Цена не может быть отрицательной.')
        return price
