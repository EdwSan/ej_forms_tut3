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

#Form employee
# @login_required
# def employee_data(request):
#     if request.method == 'POST':
#         form = EmployedForm(request.method == "POST")
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Los datos han sido creados correctamente")
#             return redirect('home')
#         else:
#             messages.error(request, "Los datos no son válidos")
#             return render(request, 'main/empleados/employe.html', {'form':form})
#     else:
#         form = EmployedForm()
#     return render(request, 'main/empleados/employe.html', {'form':form})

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
def employee_detail(request, pk=None):
    emp = Employee.objects.get(id=pk)   
    if request.method == 'POST':
        form = EmployedForm(data=request.POST, instance=emp)
        # Se valida el formulario con los datos del autor
        if form.is_valid():
            form.save()
            messages.success(request, "Los datos han sido modificados correctamente")
            return redirect('employe_list')
        else:
            context = {'emp': emp, 'form': form, }
            render(request, 'main/empleados/employe_detail.html', context)
    else:
        form = EmployedForm(instance=emp)
        context = { 'emp': emp, 'form': form, }
    return render(request, 'main/empleados/employe_detail.html', context)

#Employe create
@login_required
def employee_create(request):
    if request.method == 'POST':
        form = EmployedForm(data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Los datos han sido creados correctamente")
            return redirect('employe_list')
        else:
            render(request, 'main/empleados/employe_create.html', {'form':form})
    else:
        form = EmployedForm()
    return render(request, 'main/empleados/employe_create.html', {'form':form})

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