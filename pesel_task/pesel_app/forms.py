from django import forms

class PESELForm(forms.Form):
    pesel = forms.CharField(label="PESEL", max_length=11, min_length=11,
                            widget=forms.TextInput(attrs={'placeholder': '11 cyfr'}))
