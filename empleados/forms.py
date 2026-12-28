from django import forms
from .models import Employee, Position
from .funciones import validar_correo

#class EmployedForm(forms.Form):
class EmployedForm(forms.ModelForm):

    class Meta:
        model = Employee
        fields = [
            'emp_name',
            'emp_salary',
            'emp_score',
            'is_employed',
            'emp_joining_date',
            'emp_ending_date',
            'emp_email',
            'emp_genero',
            'employee_positions',
        ]

    def clean_emp_name(self):
        empl_name = self.cleaned_data['emp_name']
        if empl_name == "":
            raise forms.ValidationError('Este campo no puede ser VACIO.')
        if empl_name == "Nombre" or empl_name == "nombre" or empl_name == "Name" or empl_name == "name":
            raise forms.ValidationError('Este no es un nombre válido')
        return empl_name
               
    #CharField
    emp_name = forms.CharField(
        max_length=50,
        label="Nombre",
        initial='Nombre',
        required=False,
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'id':'emp_name',
                'name':'emp_name',
                'placeholder':'Digite su nombre'
            }
        )
    )

    def clean_emp_salary(self):
        empl_salary = self.cleaned_data['emp_salary']
        if empl_salary == None:
            raise forms.ValidationError('Digite un valor válido.')
        if (empl_salary < 1300000 or empl_salary > 30000000):
            raise forms.ValidationError('El salario debe ser mayor o igual a $1.300.000 o menor o igual a $30.000.000')
        return empl_salary
    
    #IntegerField
    emp_salary = forms.IntegerField(
        label="Salario",
        required=False,
        widget=forms.NumberInput(
            attrs={
                'class':'form-control',
                'type':'number',
                'id':'emp_salary',
                'name':'emp_salary',
                'placeholder':'1300000'
            }
        )
    )

    def clean_emp_score(self):
        empl_score = self.cleaned_data['emp_score']
        if empl_score == None:
            raise forms.ValidationError('Digite un valor válido.')
        if (empl_score < 0 or empl_score > 100):
            raise forms.ValidationError('El Score debe ser mayor o igual a 0 o menor o igual a 100')
        return empl_score
    
    #FloatField
    emp_score = forms.FloatField(
        label='Score',
        required=False,
        widget=forms.NumberInput(
            attrs={
                'class':'form-control',
                'type':'number',
                'id':'emp_score',
                'name':'emp_score',
                'step':'0.01',
            }
        )

    )

    def clean_emp_email(self):
        empl_email = self.cleaned_data['emp_email']
        if empl_email == "":
            raise forms.ValidationError('Este campo no puede ser VACIO.')
        if ( validar_correo(empl_email) ):
            raise forms.ValidationError('Digite un correo en formato válido ejemplo: example@example.com')
        return empl_email
       
    #EmailField
    emp_email = forms.EmailField(
        label="Email",
        required=True,
        widget=forms.EmailInput(
            attrs={
                'class':'form-control',
                'type':'email',
                'id':'emp_email',
                'name':'emp_email'
            }
        )
    )

    def clean_is_employed(self):
        empl_is_employed = self.cleaned_data['is_employed']
        if empl_is_employed == None:
            raise forms.ValidationError('Este campo no puede ser VACIO.')
        return empl_is_employed
    
    #BooleanField
    is_employed = forms.BooleanField(
        label="Es empleado? ",
        required=False,
        widget=forms.CheckboxInput(
            attrs={
                'class':'form-check-input m-2 p-1',
                'id':'is_employed',
                'name':'is_employed',
            }
        )
    )


    #CharField
    """emp_telefone = forms.CharField(
        max_length=13,
        label="Telefono",
        required=False,
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'id':'emp_telefone',
                'name':'emp_telefone',
            }
        )
    )"""

    #DateField
    emp_joining_date = forms.DateField(
        label="Fecha de ingreso",
        required=True,
        widget=forms.DateInput(
            format='%Y-%m-%d',
            attrs={
                'class':'form-control',
                'type':'date',
                'id':'emp_joining_date',
                'name':'emp_joining_date',
            }
        )
    )
    
    #DateTimeField
    emp_ending_date = forms.DateTimeField(
        label="Fecha de egreso",
        required=False,
        widget=forms.DateTimeInput(
            format='%Y-%m-%dT%H:%M',
            attrs={
                'class':'form-control',
                'type':'datetime-local',
                'id':'emp_ending_date',
                'name':'emp_ending_date',
            }
        )
    )

    #FileField
    """emp_file = forms.FileField(
        label="Subir archivo",
        required=False,       
        widget=forms.ClearableFileInput(
            attrs={
                'class':'form-control',
                'id':'emp_file',
                'name':'emp_file',
            }
        )
    )"""
    #ImageField
    """emp_image = forms.ImageField(
        label="Subir imagen",
        required=False,       
        widget=forms.ClearableFileInput(
            attrs={
                'class':'form-control',
                'id':'emp_image',
                'name':'emp_image',
            }
        )
    )"""
    #URLField
    """emp_url = forms.URLField(
        label="URL",
        required=False,       
        widget=forms.URLInput(
            attrs={
                'class':'form-control',
                'id':'emp_url',
                'name':'emp_url',
            }
        )
    )"""  
    genero = [
        ('Masculino', 'Masculino'),
        ('Femenino', 'Femenino'),
        ('Otro', 'Otro')
    ]
    #ChoiceField
    emp_genero = forms.ChoiceField(
        label="Genero",
        required=False, 
        choices = genero,      
        widget=forms.Select(
            attrs={
                'class':'form-select',
                'id':'emp_genero',
                'name':'emp_genero',
            }
        )
    )

    def clean_employee_positions(self):
        employee_positions = self.cleaned_data['employee_positions']
        if employee_positions == None:
            raise forms.ValidationError('Este campo no puede ser VACIO.')
        return employee_positions

    #ManyToManyField
    employee_positions = forms.ModelMultipleChoiceField(
        label='Posición',
        queryset=Position.objects.all(),
        widget = forms.CheckboxSelectMultiple(
            attrs={
                'class':'form-check-input',
                'id':'employee_positions',
                'name':'employee_positions',
            }
        )
    )