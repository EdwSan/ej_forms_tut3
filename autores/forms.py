from django import forms
from django.forms import ModelForm
from django.utils.html import format_html, format_html_join
from django.utils.safestring import mark_safe
from .models import Author, Book
from .models import Departament, City
from .funciones import validar_correo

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

    def clean_email(self):
        email = self.cleaned_data['email']
        if email == "":
            raise forms.ValidationError('Este campo no puede ser VACIO.')
        if ( validar_correo(email) ):
            raise forms.ValidationError('Digite un correo en formato válido ejemplo: example@example.com')
        return email
       
    #EmailField
    email = forms.EmailField(
        label="Email",
        required=True,
        widget=forms.EmailInput(
            attrs={
                'class':'form-control',
                'type':'email',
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
    

class AuthorTransferWidget(forms.SelectMultiple):
    def render(self, name, value, attrs=None, renderer=None):
        attrs = attrs or {}
        original_attrs = attrs.copy()
        original_attrs["data-author-original"] = "true"
        original_attrs["style"] = "display: none;"
        original_select = super().render(
            name,
            value,
            attrs=original_attrs,
            renderer=renderer,
        )

        selected_values = set(self.format_value(value))
        available_options = []
        assigned_options = []

        for option_value, option_label in self.choices:
            option = (str(option_value), option_label)
            if str(option_value) in selected_values:
                assigned_options.append(option)
            else:
                available_options.append(option)

        available_html = format_html_join(
            "",
            '<option value="{}">{}</option>',
            available_options,
        )
        assigned_html = format_html_join(
            "",
            '<option value="{}">{}</option>',
            assigned_options,
        )

        script = mark_safe(
            """
            (function () {
                const script = document.currentScript;
                const root = script.parentElement;
                const original = root.querySelector("[data-author-original]");
                const search = root.querySelector("[data-author-search]");
                const available = root.querySelector("[data-author-available]");
                const assigned = root.querySelector("[data-author-assigned]");
                const addButton = root.querySelector("[data-author-add]");
                const removeButton = root.querySelector("[data-author-remove]");

                function syncOriginal() {
                    const assignedValues = new Set(
                        Array.from(assigned.options, option => option.value)
                    );
                    Array.from(original.options).forEach(option => {
                        option.selected = assignedValues.has(option.value);
                    });
                }

                function moveSelected(source, target) {
                    Array.from(source.selectedOptions).forEach(option => {
                        option.selected = false;
                        target.appendChild(option);
                    });
                    syncOriginal();
                }

                search.addEventListener("input", () => {
                    const term = search.value.toLowerCase();
                    Array.from(available.options).forEach(option => {
                        option.hidden = !option.text.toLowerCase().includes(term);
                    });
                });

                addButton.addEventListener("click", () => {
                    moveSelected(available, assigned);
                });

                removeButton.addEventListener("click", () => {
                    moveSelected(assigned, available);
                });

                syncOriginal();
            })();
            """
        )

        return format_html(
            '<div data-author-transfer="true" class="border rounded p-3">'
            '<div class="mb-3">'
            '<label for="authors_search" class="form-label">'
            'Buscar autores disponibles'
            '</label>'
            '<input id="authors_search" data-author-search="true" '
            'class="form-control" type="search" '
            'placeholder="Digite nombre o apellido">'
            '</div>'
            '<div class="row g-3">'
            '<div class="col-md-5">'
            '<label for="authors_available" class="form-label">'
            'Autores disponibles'
            '</label>'
            '<select id="authors_available" data-author-available="true" '
            'class="form-select" multiple size="8">{}</select>'
            '</div>'
            '<div class="col-md-2 d-flex flex-column justify-content-center gap-2">'
            '<button type="button" data-author-add="true" '
            'class="btn btn-outline-primary">Agregar &raquo;</button>'
            '<button type="button" data-author-remove="true" '
            'class="btn btn-outline-secondary">&laquo; Quitar</button>'
            '</div>'
            '<div class="col-md-5">'
            '<label for="authors_assigned" class="form-label">'
            'Autores asignados al libro'
            '</label>'
            '<select id="authors_assigned" data-author-assigned="true" '
            'class="form-select" multiple size="8">{}</select>'
            '</div>'
            '</div>'
            '{}'
            '<script>{}</script>'
            '</div>',
            available_html,
            assigned_html,
            original_select,
            script,
        )


class AuthorMultipleChoiceField(forms.ModelMultipleChoiceField):
    def label_from_instance(self, obj):
        return f"{obj.first_name} {obj.last_name}"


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
    authors = AuthorMultipleChoiceField(
        queryset=Author.objects.all(),
        label="Autores",
        required=False,
        widget=AuthorTransferWidget(
            attrs={
                'class':'form-select',
                'id':'authors',
                'name':'authors',
            }
        ),
    )


class BookFormSingle(ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields["authors"].queryset = self.instance.authors.all()
        else:
            self.fields["authors"].queryset = Author.objects.none()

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
    #ManyToManyField
    authors = forms.ModelMultipleChoiceField(
        label='Autores',
        queryset=Author.objects.all(),
        widget = forms.SelectMultiple(
            attrs={
                'class':'form-select',
                'id':'authors',
                'name':'authors',
            }
        )
    )
