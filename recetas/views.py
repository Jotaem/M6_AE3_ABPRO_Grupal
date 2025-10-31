# recetas/views.py
from django.views.generic import ListView, DetailView, TemplateView
from django.shortcuts import render, redirect
from .models import Receta
from .forms import ContactForm

class RecetasListView(ListView):
    model = Receta
    # El template que usará esta vista
    template_name = 'recetas/recetas_list.html'
    # El nombre de la variable en el template (por defecto es object_list)
    context_object_name = 'recetas'

class RecetaDetailView(DetailView):
    model = Receta
    # El template que usará esta vista
    template_name = 'recetas/receta_detail.html'
    # El nombre de la variable en el template (por defecto es object o el nombre del modelo en minúsculas)
    context_object_name = 'receta'

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Aquí normalmente enviarías un correo electrónico.
            # Por ahora, solo redirigimos a una página de éxito.
            print(form.cleaned_data) # Imprime los datos en la consola del servidor
            return redirect('contact-success')
    else:
        form = ContactForm()
    
    return render(request, 'recetas/contact.html', {'form': form})

class ContactSuccessView(TemplateView):
    template_name = 'recetas/contact_success.html'
