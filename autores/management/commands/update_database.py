from django.core.management.base import BaseCommand
from django.conf import settings
from autores.models import Author, Book, Book_Author
from empleados.models import Employee, Position, Employee_Position
import csv
import chardet


def Actualizar_tabla(nom_tabla, archivo_csv):
    help = "Cargando {nom_tabla.__name__}  desde archivo {archivo_csv}"
    print(f"Cargando {nom_tabla.__name__}  desde archivo {archivo_csv}")
    
    data = settings.BASE_DIR / 'autores' / 'data' / archivo_csv
    with open(data, 'rb') as file:
        raw_data = file.read()
        result = chardet.detect(raw_data)
        encoding = result['encoding'] or 'utf-8'

    print(f"Detected encoding: {encoding}")

    with open(data, 'r', encoding=encoding) as csvfile:
        lector = csv.DictReader(csvfile)
        
        for row in lector:
            # Extrae 'id' si existe para no romper la secuencia autoincremental de la BD
            id_csv = row.pop('id', 'Sin ID')
            registro = nom_tabla.objects.create(**row)
            
        # Imprime el objeto creado (usando su __str__) y su nuevo ID real en la BD
        print(f"Dato adicionado {nom_tabla.__name__}: {registro} | ID BD: {registro.id}")

    help = f"La tabla de {nom_tabla.__name__} fue populada con éxito."
    print(f'La tabla de {nom_tabla.__name__} fue populada con éxito.')

# This command loads department and municipality data from CSV files into the database.
class Command(BaseCommand):
    help = "Cargar los datos de archivos CSV "

    def handle(self, *args, **options):

        #Actualizar_tabla(Author, 'autores.csv')
        #Actualizar_tabla(Book, 'libros.csv')
        #Actualizar_tabla(Book_Author, 'autores_libros.csv')
        #Actualizar_tabla(Position, 'posiciones.csv')
        Actualizar_tabla(Employee, 'empleados.csv')
        Actualizar_tabla(Employee_Position, 'empleados_posiciones.csv')

        self.stdout.write(self.style.SUCCESS("Datos cargados correctamente desde archivos CSV."))
        print("Datos cargados correctamente desde archivos CSV.")