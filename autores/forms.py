from django import forms
from django.forms import ModelForm
from .models import Author, Book
from .models import Departament, City

class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ["first_name", "last_name", "title", "email", "birth_date",  "born_departament", "born_city"]

    #CharField
    first_name = forms.CharField(
        max_length=50,
        label="Nombres",
        required=True,
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'id':'first_name',
                'name':'first_name',
                'placeholder':'Digite sus nombres',
                'autocapitalize':'on',
            }
        )
    )

    #CharField
    last_name = forms.CharField(
        max_length=50,
        label="Apellidos",
        required=True,
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'id':'last_name',
                'name':'last_name',
                'placeholder':'Digite sus apellidos',
            }
        )
    )

    TITLE_CHOICES = {
        "MR": "Mr.",
        "MRS": "Mrs.",
        "MS": "Ms.",
    }
    #ChoiceField
    title = forms.ChoiceField(
        label="Titulo",
        required=False, 
        choices = TITLE_CHOICES,      
        widget=forms.Select(
            attrs={
                'class':'form-select',
                'id':'title',
                'name':'title',
            }
        )
    )

    #EmailField
    email = forms.EmailField(
        label="Email",
        required=False,
        widget=forms.EmailInput(
            attrs={
                'class':'form-control',
                'id':'email',
                'name':'email',
                'placeholder':'Email',
            }
        )
    )

    #DateField
    birth_date = forms.DateField(
        label="Fecha de cumpleaños",
        required=True,
        widget=forms.DateInput(
            format='%Y-%m-%d', # Use the format YYYY-MM-DD 
            attrs={
                'class':'form-control',
                'type':'date',
                'id':'birth_date',
                'name':'birth_date',
            }
        )
    )

    #ModelChoiceField
    born_departament = forms.ModelChoiceField(
        queryset=Departament.objects.all(),
        label="Departamento de nacimiento",
        required=True,
        widget=forms.Select(
            attrs={
                'class':'form-select',
                'id':'born_departament',
                'name':'born_departament',
                'hx-get': '/load_cities/', 
                "hx-target": "#born_city", 
            }
        )
    )

    #ModelChoiceField
    born_city = forms.ModelChoiceField(
        queryset=City.objects.none(),
        label="Ciudad de nacimiento",
        required=True,
        widget=forms.Select(
            attrs={
                'class':'form-select',
                'id':'born_city',
                'name':'born_city',
            }
        )
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if "born_departament" in self.data:
            try:
                departament_id = int(self.data.get("born_departament"))
                self.fields["born_city"].queryset = City.objects.filter(departament_id=departament_id)
            except (ValueError, TypeError):
                self.fields["born_city"].queryset = City.objects.none()
        elif self.instance.pk:
            # Editing an existing author: show cities for the author's department
            departament = self.instance.born_departament
            self.fields["born_city"].queryset = City.objects.filter(departament=departament)
            self.fields["born_city"].initial = self.instance.born_city
        else:
            self.fields["born_city"].queryset = City.objects.none()

# Campos para el filtro de búsqueda
class AuthorFormFilter(forms.ModelForm):
    class Meta:
        model = Author
        fields = ["first_name", "last_name", "title", "email", "birth_date",  "born_departament", "born_city"]


    #ModelChoiceField
    born_departament = forms.ModelChoiceField(
        queryset=Departament.objects.all(),
        label="Departamento de nacimiento",
    )

    #ModelChoiceField
    born_city = forms.ModelChoiceField(
        queryset=City.objects.none(),
        label="Ciudad de nacimiento",
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if "born_departament" in self.data:
            try:
                departament_id = int(self.data.get("born_departament"))
                print(f"Departament ID: {departament_id}")  # Debugging line
                self.fields["born_city"].queryset = City.objects.filter(departament_id=departament_id)
            except (ValueError, TypeError):
                self.fields["born_city"].queryset = City.objects.none()
        else:
            self.fields["born_city"].queryset = City.objects.none()
    

class BookForm(ModelForm):
    class Meta:
        model = Book
        fields = ["name", "isbn", "authors"]
    
    #CharField
    name = forms.CharField(
        max_length=50,
        label="Nombre del libro",
        required=True,
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'id':'name',
                'name':'name',
                'placeholder':'Digite el nombre del libro'
            }
        )
    )
    #CharField
    isbn = forms.CharField(
        max_length=50,
        label="ISBN",
        required=True,
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'id':'isbn',
                'name':'isbn',
                'placeholder':'Digite el ISBN del libro'
            }
        )
    )

    #ModelMultipleChoiceField
    authors = forms.ModelMultipleChoiceField(
        queryset=Author.objects.all(),
        label="Autores",
        required=False,
        widget=forms.SelectMultiple(
            attrs={
                'class':'form-select',
                'id':'authors',
                'name':'authors',
            }
        )
    )
