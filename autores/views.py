from django.shortcuts import render, redirect
from .forms import AuthorForm, BookForm, BookFormSingle
from .models import Author, Book, Departament, City
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import ListView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .filters import AuthorFilter, AuthorFilter2
from django.core.paginator import Paginator
from django.contrib.auth.mixins import LoginRequiredMixin

Num_Author_Pages = 50  # Número de autores por página para la paginación

# Vistas de Author con funciones

#Form author
# @login_required
# def author_create(request):
#     if request.method == 'POST':
#         form = AuthorForm(data=request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Los datos han sido creados correctamente")
#             return redirect('author_list')
#         else:
#             render(request, 'main/autores/author_create.html', {'form':form})
#     else:
#         form = AuthorForm()
#     return render(request, 'main/autores/author_create.html', {'form':form})


# Load cities based on selected departament
@login_required
def load_cities(request):
    departament_id = request.GET.get("born_departament")
    print(f"Departament ID: {departament_id}")
    # If no departament is selected, return an empty list of cities
    if not departament_id:
        return render(request, "main/autores/city_options.html", {"cities": []})
    else:
        cities = City.objects.filter(departament_id=departament_id)
        return render(request, "main/autores/city_options.html", {"cities": cities})

#List author
#@login_required
# def author_list(request):
#     autores = Author.objects.all()
#     return render(request, 'main/autores/author_list.html', {'autores':autores})

#List author with filter
#@login_required
# def author_list_filter(request):

#     autores = Author.objects.all()
    
#     fromdate = request.GET.get('fromdate')
#     todate = request.GET.get('todate')
#     if fromdate and todate:
#         autores = Author.objects.filter(birth_date__range=[fromdate, todate])
    
#     return render(request, 'main/autores/author_list_filter.html', {'autores':autores, 'fromdate': fromdate, 'todate': todate})


#List author with filter2
# @login_required
# def author_list_filter2(request):
    
#     autores = Author.objects.all()

#     # Guardar los valores para filtrar por título, nombre, apellido y rango de fechas
#     title = request.GET.get('title') # Get title choice from GET request

#     # Filtrar por título, nombre, apellido y rango de fechas
#     myFilter = AuthorFilter(request.GET, queryset=autores)	
#     autores = myFilter.qs  # Get the filtered queryset

#     #Setup Paginator
#     is_paginated = True
#     paginator = Paginator(autores, Num_Author_Pages)  # Show 50 authors per page
#     page_number = request.GET.get('page')
#     autores = paginator.get_page(page_number)

#     TITLE_CHOICES = {
#         "MR": "Mr.",
#         "MRS": "Mrs.",
#         "MS": "Ms.",
#     }
#     context = {
#         'autores': autores,
#         'myFilter': myFilter,
#         'TITLE_CHOICES': TITLE_CHOICES,
#         'title': title,
#         'is_paginated': is_paginated,
#     }   
#     return render(request, 'main/autores/author_list_filter2.html', context)

# Dictionary to map field names to display names
# This dictionary is used to display field names in the template
List_fields_Dict = {
    "first_name": "Nombres",
    "last_name": "Apellidos",
    "title": "Título",
    "email": "Email",
    "birth_date": "Cumpleaños",
    "born_departament__name": "Depto Nac.",
    "born_city__name": "Ciudad Nac.",
}

#List author with filter3
# @login_required
# def author_list_filter3(request):
#     autores = Author.objects.all()

#     # Filtrar por título, nombre, apellido y rango de fechas
#     myFilter = AuthorFilter2(request.GET, queryset=autores)	
#     autores = myFilter.qs  # Get the filtered queryset

#     # Obtener campos de ordenamiento seleccionados
#     selected_ordering = request.GET.getlist('ordering')
#     if selected_ordering:
#         autores = autores.order_by(*selected_ordering)

#     form = myFilter.form

#     #Setup Paginator
#     is_paginated = True
#     paginator = Paginator(autores, Num_Author_Pages)  # Show 50 authors per page
#     page_number = request.GET.get('page')
#     autores = paginator.get_page(page_number)

#     context = {
#         'autores': autores,
#         'form': form,
#         'is_paginated': is_paginated,  
#         'List_fields_Dict': List_fields_Dict,
#         'selected_ordering': selected_ordering,
#     }
    
#     return render(request, 'main/autores/author_list_filter3.html', context)

#Update author
# @login_required
# def author_update(request, pk=None):
#     author = Author.objects.get(id=pk)   
#     if request.method == 'POST':
#         form = AuthorForm(data=request.POST, instance=author)
#         # Se valida el formulario con los datos del autor
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Los datos han sido modificados correctamente")
#             return redirect('author_list')
#         else:
#             context = { 'author': author, 'form': form, }
#             render(request, 'main/autores/author_update.html', context)
#     else:
#         form = AuthorForm(instance=author)
#         context = { 'author': author, 'form': form, }
#     return render(request, 'main/autores/author_update.html', context)

#Delete author
# @login_required
# def author_delete(request, pk=None):
#     author = Author.objects.get(id=pk)
#     form = AuthorForm( instance=author)
#     # coloca el atributo disable en c/u de los campos
#     form.fields['first_name'].widget.attrs['disabled'] = True
#     form.fields['last_name'].widget.attrs['disabled'] = True
#     form.fields['title'].widget.attrs['disabled'] = True
#     form.fields['email'].widget.attrs['disabled'] = True
#     form.fields['birth_date'].widget.attrs['disabled'] = True
#     form.fields['born_city'].widget.attrs['disabled'] = True
#     form.fields['born_departament'].widget.attrs['disabled'] = True
#     if request.method == 'POST':
#         author.delete()
#         messages.success(request, "Los datos han sido eliminados correctamente")
#         return redirect('author_list')
#     return render(request, 'main/autores/author_delete.html', {'form': form, 'author': author})



# Vistas de Book.
# Utilizando funciones para crear las vistas de libros

#create book
# @login_required
# def book_create(request):
#     if request.method == 'POST':
#         book_form = BookForm(request.POST)
#         if book_form.is_valid():
#             book_form.save()
#             messages.success(request, "Los datos han sido agregados correctamente")
#             return redirect('book_list')
#         else:
#             render(request, 'main/autores/book_create.html', {'book_form':book_form})
#     else:
#         book_form = BookForm()
#     return render(request, 'main/autores/book_create.html', {'book_form':book_form})

#list book
# @login_required
# def book_list(request):
#     libros = Book.objects.all()
#     return render(request, 'main/autores/book_list.html', {'libros':libros})

#update book
# @login_required
# def book_update(request, id):
#     book = Book.objects.get(id=id)

#     if request.method == 'POST':
#         book_form = BookForm(request.POST, instance=book)
#         if book_form.is_valid():
#             book_form.save()
#             messages.success(request, "Los datos han sido modificados correctamente")
#             return redirect('book_list')
#         else:
#             # Si el formulario no es válido, se vuelve a renderizar con los errores
#             # y los datos actuales del libro
#             book_form = BookForm(request.POST, instance=book)
#             render(request, 'main/autores/book_update.html', {'book_form':book_form, 'book':book})
#     else:
#         book_form = BookForm(instance=book)
#     return render(request, 'main/autores/book_update.html', {'book_form':book_form, 'book':book})

#detail book
# @login_required
# def book_detail(request, id):
#     libro = Book.objects.get(id=id)
#     return render(request, 'main/autores/book_detail.html', {'libro':libro})

#delete book
# @login_required
# def book_delete(request, id):
#     book = Book.objects.get(id=id)
#     book_form_single  = BookFormSingle(instance=book)
#     book_form_single.fields['name'].widget.attrs['disabled'] = True
#     book_form_single.fields['isbn'].widget.attrs['disabled'] = True
#     book_form_single.fields['authors'].widget.attrs['disabled'] = True
#     if request.method == 'POST':
#         book.delete()
#         messages.success(request, "Los datos han sido eliminados correctamente.")
#         return redirect('book_list')
#     return render(request, 'main/autores/book_delete.html', {'book_form_single':book_form_single,'book':book})


# Utilizacon de clases para crear las vistas de 
# ListView, CreateView, UpdateView, DeleteView
# se utiliza la clase LoginRequiredMixin para
# validar que las clases requieran Login 
# de la seccion de Libros

class BookListView(LoginRequiredMixin, ListView):
    model = Book
    template_name = 'main/autores/book_list.html'
    context_object_name = 'libros'    

class BookCreateView(LoginRequiredMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = 'main/autores/book_create.html'
    success_url = reverse_lazy('book_list')

    def form_valid(self, form):
        messages.success(self.request, "Los datos han sido creados correctamente")
        return super().form_valid(form) 

class BookUpdateView(LoginRequiredMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'main/autores/book_update.html'
    success_url = reverse_lazy('book_list')

    def form_valid(self, form):
        messages.success(self.request, "Los datos han sido modificados correctamente")
        return super().form_valid(form)

class BookDeleteView(LoginRequiredMixin, DeleteView):
    model = Book
    form_class = BookFormSingle
    template_name = 'main/autores/book_delete.html'
    success_url = reverse_lazy('book_list')
 
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        form = BookFormSingle(instance=self.object)
        for field in form.fields.values():
            field.disabled = True
        context["form"] = form
        return context

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        for field in form.fields.values():
            field.disabled = True
        return form

    def form_valid(self, form):
        messages.success(self.request, "Los datos han sido eliminados correctamente")
        return super().form_valid(form)

# class BookListViewFilter(LoginRequiredMixin, ListView):
#     model = Author
#     template_name = 'main/autores/book_list.html'
#     context_object_name = 'libro'
#     paginate_by = Num_Author_Pages  # Show 50 authors per page
#     is_paginated = True


    # def get_queryset(self):
    #     autores = Author.objects.all()
    #     self.myFilter = AuthorFilter2(self.request.GET, queryset=autores)
    #     qs = self.myFilter.qs

    #     selected_ordering = self.request.GET.getlist('ordering')
    #     if selected_ordering:
    #         qs = qs.order_by(*selected_ordering)
    #     return qs

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     context['form'] = self.myFilter.form
    #     context['is_paginated'] = self.is_paginated
    #     context['List_fields_Dict'] = List_fields_Dict
    #     context['selected_ordering'] = self.request.GET.getlist('ordering')
    #     return context


# Utilizacon de clases para crear las vistas de 
# ListView, CreateView, UpdateView, DeleteView
# se utiliza la clase LoginRequiredMixin para
# validar que las clases requieran Login
# de la seccion de Autores
class AuthorListView(LoginRequiredMixin, ListView):
    model = Author
    template_name = 'main/autores/author_list.html'
    context_object_name = 'autores'

class AuthorCreateView(LoginRequiredMixin, CreateView):
    model = Author
    form_class = AuthorForm
    template_name = 'main/autores/author_create.html'
    success_url = reverse_lazy('author_list_filter4')

    def form_valid(self, form):
        messages.success(self.request, "Los datos han sido creados correctamente")
        return super().form_valid(form) 

class AuthorUpdateView(LoginRequiredMixin, UpdateView):
    model = Author
    form_class = AuthorForm
    template_name = 'main/autores/author_update.html'
    success_url = reverse_lazy('author_list_filter4')

    def form_valid(self, form):
        messages.success(self.request, "Los datos han sido modificados correctamente")
        return super().form_valid(form)

class AuthorDeleteView(LoginRequiredMixin, DeleteView):
    model = Author
    template_name = 'main/autores/author_delete.html'
    success_url = reverse_lazy('author_list_filter4')
 
    def form_valid(self, form):
        messages.success(self.request, "Los datos han sido eliminados correctamente")
        return super().form_valid(form)

class AuthorListViewFilter(LoginRequiredMixin, ListView):
    model = Author
    template_name = 'main/autores/author_list_filter4.html'
    context_object_name = 'autores'
    paginate_by = Num_Author_Pages  # Show 50 authors per page
    is_paginated = True


    def get_queryset(self):
        autores = Author.objects.all()
        self.myFilter = AuthorFilter2(self.request.GET, queryset=autores)
        qs = self.myFilter.qs

        selected_ordering = self.request.GET.getlist('ordering')
        if selected_ordering:
            qs = qs.order_by(*selected_ordering)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = self.myFilter.form
        context['is_paginated'] = self.is_paginated
        context['List_fields_Dict'] = List_fields_Dict
        context['selected_ordering'] = self.request.GET.getlist('ordering')
        return context