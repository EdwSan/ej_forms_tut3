from django.core.management.base import BaseCommand
from django.conf import settings
from autores.models import Author, Book, Book_Author
from empleados.models import Employee, Position, Employee_Position
import csv
import chardet
from datetime import datetime


def _leer_csv(archivo_csv):
    data = settings.BASE_DIR / 'autores' / 'data' / archivo_csv
    with open(data, 'rb') as file:
        raw_data = file.read()
        result = chardet.detect(raw_data)
        encoding = result['encoding'] or 'utf-8'

    print(f"Detected encoding: {encoding}")

    with open(data, 'r', encoding=encoding, newline='') as csvfile:
        return list(csv.DictReader(csvfile))


def Actualizar_tabla(nom_tabla, archivo_csv):
    help = "Cargando {nom_tabla.__name__}  desde archivo {archivo_csv}"
    print(f"Cargando {nom_tabla.__name__}  desde archivo {archivo_csv}")
    
    for row in _leer_csv(archivo_csv):
        # Extrae 'id' si existe para no romper la secuencia autoincremental de la BD
        row.pop('id', None)
        registro = nom_tabla.objects.create(**row)
        # Imprime el objeto creado (usando su __str__) y su nuevo ID real en la BD
        print(f"Dato adicionado {nom_tabla.__name__}: {registro} | ID BD: {registro.id}")

    help = f"La tabla de {nom_tabla.__name__} fue populada con éxito."
    print(f'La tabla de {nom_tabla.__name__} fue populada con éxito.')


def Actualizar_tabla_por_nombre(nom_tabla, archivo_csv):
    help = "Actualizando {nom_tabla.__name__} desde archivo {archivo_csv}"
    print(f"Actualizando {nom_tabla.__name__} desde archivo {archivo_csv}")

    for row in _leer_csv(archivo_csv):
        row.pop('id', None)
        first_name = row.pop('first_name')
        last_name = row.pop('last_name')

        if row.get('birth_date'):
            row['birth_date'] = datetime.strptime(
                row['birth_date'], '%Y/%m/%d'
            ).date()
        else:
            row['birth_date'] = None

        registro, creado = nom_tabla.objects.update_or_create(
            first_name=first_name,
            last_name=last_name,
            defaults=row,
        )
        accion = "adicionado" if creado else "actualizado"
        print(
            f"Dato {accion} {nom_tabla.__name__}: {registro} "
            f"| ID BD: {registro.id}"
        )

    print(f"La tabla de {nom_tabla.__name__} fue actualizada con éxito.")

# This command loads department and municipality data from CSV files into the database.
class Command(BaseCommand):
    help = "Cargar los datos de archivos CSV "

    def handle(self, *args, **options):

        Actualizar_tabla_por_nombre(Author, 'Autores_Update.csv')
        #Actualizar_tabla(Author, 'autores_add.csv')
        #Actualizar_tabla(Book, 'libros.csv')
        #Actualizar_tabla(Book_Author, 'autores_libros.csv')
        #Actualizar_tabla(Position, 'posiciones.csv')
        #Actualizar_tabla(Employee, 'empleados.csv')
        #Actualizar_tabla(Employee_Position, 'empleados_posiciones.csv')

        self.stdout.write(self.style.SUCCESS("Datos cargados correctamente desde archivos CSV."))
        print("Datos cargados correctamente desde archivos CSV.")