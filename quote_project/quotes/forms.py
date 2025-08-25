from django import forms
from quote_project.quotes.models import Quote, Source

class QuoteForm(forms.ModelForm):
    source_name = forms.CharField(max_length=100, label="Источник (название)")
    source_type = forms.ChoiceField(choices=Source.type.field.choices, label="Тип источника")

    class Meta:
        model = Quote
        fields = ['text', 'weight']
        labels = {
            'text': 'Цитата',
            'weight': 'Вес (чем выше — тем чаще показывается)'
        }

    def save(self, commit=True):
        source_name = self.cleaned_data['source_name']
        source_type = self.cleaned_data['source_type']

        source, created = Source.objects.get_or_create(
            name=source_name,
            defaults={'type': source_type}
        )

        quote = super().save(commit=False)
        quote.source = source

        if commit:
            quote.save()
        return quote