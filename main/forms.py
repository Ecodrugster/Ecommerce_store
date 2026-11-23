from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):
    """Форма добавления отзыва к товару."""

    class Meta:
        model = Review
        fields = ['author', 'rating', 'text']
        labels = {
            'author': 'Ваше имя',
            'rating': 'Оценка',
            'text': 'Текст отзыва',
        }
        widgets = {
            'author': forms.TextInput(attrs={'placeholder': 'Введите ваше имя'}),
            'rating': forms.Select(),
            'text': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Поделитесь впечатлениями о товаре'}),
        }
