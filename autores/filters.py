import django_filters
from autores.models import Author, Departament, City
from autores.forms import AuthorFormFilter
from django import forms

TITLE_CHOICES = {
    "MR": "Mr.",
    "MRS": "Mrs.",
    "MS": "Ms.",
}

class AuthorFilter(django_filters.FilterSet):

    first_name = django_filters.CharFilter(
        field_name='first_name',
        lookup_expr='icontains',
        label='Nombres',
    )
    
    last_name = django_filters.CharFilter(
        field_name='last_name',
        lookup_expr='icontains',
        label='Apellidos',
    )

    title = django_filters.TypedChoiceFilter(
        field_name='title',
        choices=TITLE_CHOICES,
        label='Titulo',
    )

    start_date = django_filters.DateFilter(
        field_name='birth_date',
        lookup_expr='gte',
        label='Fecha nac. desde',
    )

    end_date = django_filters.DateFilter(
        field_name='birth_date',
        lookup_expr='lte',
        label='Fecha nac. hasta',
    )

    class Meta:
        model = Author
        fields = ['first_name', 'last_name', 'title']
        order_by = ['first_name', 'last_name']

class AuthorFilter2(django_filters.FilterSet):
    # Define the fields to filter
    # These fields should match the Author model fields
    # 'birth_date': ['gt', 'lt'],
    class Meta:
        model = Author
        fields = {
            'first_name': ['icontains'], 
            'last_name': ['icontains'], 
            'title': ['exact'], 
            'email': ['icontains'],
            'birth_date': ['exact'],
            'born_departament': ['exact'],
            'born_city': ['exact'],
        }
    
    # Specify the form class to use for the filter
    form_class = AuthorFormFilter

    # Use the custom form for filtering
    # This allows you to use the custom form defined in forms.py
    first_name = django_filters.CharFilter(
        field_name='first_name',
        lookup_expr='icontains',
        label='Nombres:',
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'id': 'first_name',
                'name': 'first_name',
                'placeholder': 'Nombres',
                'autocapitalize': 'on',
            }
        )
    )

    # This field is used to filter by last name
    last_name = django_filters.CharFilter(
        field_name='last_name', 
        lookup_expr='icontains',
        label='Apellidos:',
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'id': 'last_name',
                'name': 'last_name',
                'placeholder': 'Apellidos',
                'autocapitalize': 'on',
            }
        )
    )
    # This field is used to filter by title
    title = django_filters.ChoiceFilter(
        field_name='title',
        choices=TITLE_CHOICES,
        label='Titulo:',
        widget=forms.Select(
            attrs={
                'class': 'form-select',
                'id': 'title',
                'name': 'title',
            }
        )
    )
    # This field is used to filter by email
    # It uses an icontains lookup to allow partial matches
    email = django_filters.CharFilter(
        field_name='email',
        lookup_expr='icontains',
        label='Email:',
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'id': 'email',
                'name': 'email',
                'placeholder': 'Email',
            }
        )
    )

    # birth_date = django_filters.DateFilter(
    #     field_name='birth_date',
    #     lookup_expr='exact',
    #     label='Fecha de nac.:',
    #     widget=forms.DateInput(
    #         attrs={
    #             'class': 'form-control',
    #             'id': 'birth_date',
    #             'name': 'birth_date',
    #             'type': 'date',
    #         }
    #     )
    # )

    # This field is used to filter by birth date
    # It uses an exact lookup to match the date exactly
    # You can also use 'gte' and 'lt' lookups for range filtering
    birth_date__gte = django_filters.DateFilter(
        field_name='birth_date',
        lookup_expr='gte',
        label='Fecha de nac. desde:',
        widget=forms.DateInput(
            attrs={
                'class': 'form-control',
                'id': 'birth_date__gte',
                'name': 'birth_date__gte',
                'type': 'date',
            }
        )
    )
    birth_date__lt = django_filters.DateFilter(
        field_name='birth_date',
        lookup_expr='lt',
        label='Fecha de nac. hasta:',
        widget=forms.DateInput(
            attrs={
                'class': 'form-control',
                'id': 'birth_date__lt',
                'name': 'birth_date__lt',
                'type': 'date',
            }
        )
    )   
    # This field is used to filter by the department of birth
    # It uses a ModelChoiceFilter to allow selection from a dropdown of Departament objects
    born_departament = django_filters.ModelChoiceFilter(
        field_name='born_departament',
        queryset=Departament.objects.all(),
        label='Depart. de nacimiento',
        widget=forms.Select(
            attrs={
                'class': 'form-select',
                'id':'born_departament',
                'name':'born_departament',                
                'hx-get': '/load_cities/',
                'hx-target': '#born_city',
            }
        )
    )
    # This field is used to filter by the city of birth
    # It uses a ModelChoiceFilter to allow selection from a dropdown of City objects    
    born_city = django_filters.ModelChoiceFilter(
        field_name='born_city',
        queryset=City.objects.all(), 
        empty_label="------",
        label='Ciudad de nacimiento',
        widget=forms.Select(
            attrs={
                'class': 'form-select',
                'id':'born_city',
                'name':'born_city',                
            }
        )
    )