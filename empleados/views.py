from django.shortcuts import render, redirect
#from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .forms import EmployedForm
from .models import Employee
from django.contrib import messages


# Create your views here.
#def home(request):
#    return HttpResponse("<h1>Hola Mundo</h1>")
#@login_required
def home(request):
    return render(request, "main/home.html")

# Modelo sencillo
"""
def employee_data(request):
    if request.method == 'POST':
        form = EmployedForm(request.POST, request.FILES)
        if form.is_valid():
            name = form.cleaned_data['emp_name']
            salary = form.cleaned_data['emp_salary']
            score = form.cleaned_data['emp_score']
            
            #is_empl = form.cleaned_data['is_employed']
            #tel = form.cleaned_data['emp_telefone']
            #emp_joining  = form.cleaned_data['emp_joining_date']
            #emp_ending = form.cleaned_data['emp_ending_date']
            
            emp_email = form.cleaned_data['emp_email']
            
            #emp_file = form.cleaned_data['emp_file']
            #emp_image = form.cleaned_data['emp_image']
            #emp_url = form.cleaned_data['emp_url']
            
            emp_genero = form.cleaned_data['emp_genero']
            employee_positions = form.cleaned_data['employee_positions']

            empl = Employee.objects.create(
                emp_name = name, 
                emp_salary = salary, 
                emp_score = score,
                emp_email = emp_email,
                emp_genero = emp_genero,
                employee_positions = employee_positions
            )
            empl.save()
            return HttpResponse('Los datos fueron salvados del empleado')
    form = EmployedForm()
    return render(request, 'main/employe.html', {'form':form})
"""

#Form employee
@login_required
def employee_data(request):
    if request.method == 'POST':
        form = EmployedForm(request.method == "POST")
        if form.is_valid():
            form.save()
            messages.success(request, "Los datos han sido creados correctamente")
            return redirect('home')
        else:
            messages.error(request, "Los datos no son válidos")
            return render(request, 'main/empleados/employe.html', {'form':form})
    else:
        form = EmployedForm()
    return render(request, 'main/empleados/employe.html', {'form':form})

# Employee list
@login_required
def employee_list(request):
    #all_emp = Employee.objects.all().order_by("-emp_joining_date")
    all_emp = Employee.objects.all()
    context = {
        "all_emp": all_emp
    }
    #print(all_emp)
    return render(request, "main/empleados/employe_list.html", context)

#Employe detail
@login_required
def employee_detail(request, pk):
    emp = Employee.objects.get(pk=pk)
    
    if (request.method == "POST"):
        form = EmployedForm(data=request.POST, instance=emp)
        if form.is_valid():
            form.save()
            messages.success(request, "Los datos han sido modificados correctamente")
            return redirect('employe_list')
    else:
        form = EmployedForm(instance=emp)
        context = { "form": form, "emp": emp }
    return render(request, "main/empleados/employe_detail.html", context)

#Employe create
@login_required
def employee_create(request):
    if (request.method == "POST"):
        form = EmployedForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Los datos han sido guardados correctamente")
            return redirect('employe_list')
    else:
        form = EmployedForm()
    return  render(request, 'main/empleados/employe_create.html', {'form':form})

#Delete Employee
@login_required
def employee_delete(request, pk=None):
    emp = Employee.objects.get(pk=pk)
    form = EmployedForm( instance=emp)
    context = { "form": form, "emp": emp }
    form.fields['emp_name'].widget.attrs['disabled'] = True
    form.fields['emp_salary'].widget.attrs['disabled'] = True
    form.fields['emp_score'].widget.attrs['disabled'] = True
    form.fields['is_employed'].widget.attrs['disabled'] = True
    form.fields['emp_joining_date'].widget.attrs['disabled'] = True
    form.fields['emp_ending_date'].widget.attrs['disabled'] = True
    form.fields['emp_email'].widget.attrs['disabled'] = True
    form.fields['emp_genero'].widget.attrs['disabled'] = True
    form.fields['employee_positions'].widget.attrs['disabled'] = True
    if request.method == 'POST':
        emp.delete()
        messages.success(request, "Los datos han sido eliminados correctamente")
        return redirect('employe_list')
    return render(request, "main/empleados/employe_delete.html", context)