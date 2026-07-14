from django.core.management.base import BaseCommand
from django.conf import settings
from autores.models import Departament, City
import csv
import chardet

# This command loads department and municipality data from CSV files into the database.
class Command(BaseCommand):
    help = "Cargar los datos de archivos CSV -> TBL_DEPARTAMENTOS_2 y TBL_MUNICIPIOS_2"

    def handle(self, *args, **options):
        help = "Loads  DEPARTAMENTOS data from CSV file"
        data_depart = settings.BASE_DIR / '../autores' / 'data' / 'TBL_DEPARTAMENTOS_2.csv'
        with open(data_depart, 'rb') as file:
            raw_data = file.read()
            result = chardet.detect(raw_data)
            encoding = result['encoding']

            if encoding:
                print(f"Detected encoding: {encoding}")
                # Open the CSV file with the detected encoding
                with open(data_depart, 'r', encoding=encoding) as csvfile:
                    reader = csv.reader(csvfile)
                    for row in reader:
                        Departament.objects.get_or_create(id=row[0], name=row[1])
                        print(f"Added Depto: {row[1]} with ID: {row[0]}")
                print('La tabla de departamentos fue populada con éxito.')
            else:
                self.stdout.write(self.style.ERROR("Could not detect encoding of the CSV file TBL_DEPARTAMENTOS_2.csv."))
                print("Could not detect encoding of the CSV file TBL_DEPARTAMENTOS_2.csv.")
                return

        help = "Loads MUNICIPIOS data from CSV file"
        data_city = settings.BASE_DIR / '../autores' / 'data' / 'TBL_MUNICIPIOS_2.csv'
        with open(data_city, 'rb') as file:
            raw_data = file.read()
            result = chardet.detect(raw_data)
            encoding = result['encoding']

            if encoding:
                print(f"Detected encoding: {encoding}")
                # Open the CSV file with the detected encoding
                with open(data_city, 'r', encoding=encoding) as csvfile:
                    reader = csv.reader(csvfile)
                    for row in reader:
                        departament = Departament.objects.get(id=row[2])
                        print(f"Depto: {departament} with ID: {row[2]}")
                        if not departament:
                            print(f"Department {row[2]} not found for city {row[1]}")
                            continue
                        else:
                            City.objects.get_or_create(id=row[0], name=row[1], departament=departament)
                            print(f"Add city: {row[1]} con ID: {row[0]} del departament {departament.name}")
                    print('The table City is populated successfully')
            else:
                self.stdout.write(self.style.ERROR("Could not detect encoding of the CSV file TBL_DEPARTAMENTOS_2.csv."))
                print("Could not detect encoding of the CSV file TBL_DEPARTAMENTOS_2.csv.")
                return

        self.stdout.write(self.style.SUCCESS("Data loaded successfully from CSV files."))
        print("Data loaded successfully from CSV files.")