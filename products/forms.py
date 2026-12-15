from django import forms
from .models import Category


class ProductFilterForm(forms.Form):
    SORT_CHOICES = [
        ('newest', 'جدیدترین'),
        ('oldest', 'قدیمی‌ترین'),
        ('price_asc', 'ارزان‌ترین'),
        ('price_desc', 'گران‌ترین'),
    ]
    q = forms.CharField(required=False, label='جستجو')
    category = forms.ModelChoiceField(
        queryset=Category.objects.filter(is_active=True),
        to_field_name='slug', required=False, label='دسته‌بندی'
    )
    min_price = forms.IntegerField(required=False, min_value=0, label='حداقل قیمت')
    max_price = forms.IntegerField(required=False, min_value=0, label='حداکثر قیمت')
    available = forms.BooleanField(required=False, label='فقط محصولات موجود')
    sort = forms.ChoiceField(choices=SORT_CHOICES, required=False, label='مرتب‌سازی')
    page = forms.IntegerField(required=False, min_value=1, widget=forms.HiddenInput())

    def clean(self):
        data = super().clean()
        min_price = data.get('min_price')
        max_price = data.get('max_price')
        if min_price is not None and max_price is not None:
            if min_price > max_price:
                raise forms.ValidationError('حداقل قیمت نباید بیشتر از حداکثر قیمت باشد.')
        return data
