from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=100, 
        label="Tu Nombre",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    email = forms.EmailField(
        label="Tu Correo Electrónico",
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )
    message = forms.CharField(
        label="Tu Mensaje",
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
