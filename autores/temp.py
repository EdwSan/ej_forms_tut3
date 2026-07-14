

def author_list_filter3(request):
    autores = Author.objects.all()

    # Filtrar por título, nombre, apellido y rango de fechas
    myFilter = AuthorFilter2(request.GET, queryset=autores)	
    autores = myFilter.qs  # Get the filtered queryset

    # Obtener campos de ordenamiento seleccionados
    ordering = request.GET.getlist('ordering')
    if ordering:
        autores = autores.order_by(*ordering)

    form = myFilter.form

    #Setup Paginator
    is_paginated = True
    paginator = Paginator(autores, 3)  # Show 10 authors per page
    page_number = request.GET.get('page')
    autores = paginator.get_page(page_number)
    
    # Obtener los campos de ordenamiento seleccionados
    selected_ordering = request.GET.getlist('ordering')

    context = {
        'autores': autores,
        'form': form,
        'is_paginated': is_paginated,  
        'List_fields_Dict': List_fields_Dict,
        'selected_ordering': selected_ordering,
    }
    
    return render(request, 'main/autores/author_list_filter3.html', context)
