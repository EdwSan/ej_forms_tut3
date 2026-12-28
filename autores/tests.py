from datetime import date
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from django.test import TestCase

from autores.forms import BookForm, BookFormSingle
from autores.management.commands.update_database import Actualizar_tabla_por_nombre
from autores.models import Author, Book, City, Departament

# Create your tests here.


class ActualizarTablaPorNombreTests(TestCase):
    def test_actualiza_autor_por_nombre_y_apellido(self):
        departament = Departament.objects.create(name="Departamento")
        city = City.objects.create(name="Ciudad", departament=departament)
        author = Author.objects.create(
            first_name="MARY",
            last_name="SMITH",
            title="MS",
            birth_date=date(2000, 1, 1),
            email="antiguo@example.com",
            born_departament=departament,
            born_city=city,
        )
        author_id = author.pk

        with TemporaryDirectory() as temp_dir:
            data_dir = Path(temp_dir) / "autores" / "data"
            data_dir.mkdir(parents=True)
            csv_path = data_dir / "Autores_Update.csv"
            csv_path.write_text(
                "id,first_name,last_name,title,birth_date,email,"
                "born_city_id,born_departament_id\n"
                "999,MARY,SMITH,MRS,2001/04/14,nuevo@example.com,"
                f"{city.id},{departament.id}\n",
                encoding="utf-8",
            )

            with self.settings(BASE_DIR=Path(temp_dir)):
                Actualizar_tabla_por_nombre(Author, "Autores_Update.csv")

        author.refresh_from_db()
        self.assertEqual(author.pk, author_id)
        self.assertEqual(author.title, "MRS")
        self.assertEqual(author.birth_date, date(2001, 4, 14))
        self.assertEqual(author.email, "nuevo@example.com")


class BookFormTests(TestCase):
    def test_book_form_single_muestra_solo_autores_del_libro(self):
        departament = Departament.objects.create(name="Departamento")
        city = City.objects.create(name="Ciudad", departament=departament)
        author = Author.objects.create(
            first_name="MARY",
            last_name="SMITH",
            title="MS",
            born_departament=departament,
            born_city=city,
        )
        other_author = Author.objects.create(
            first_name="PATRICIA",
            last_name="JOHNSON",
            title="MS",
            born_departament=departament,
            born_city=city,
        )
        book = Book.objects.create(name="Libro", isbn="123")
        book.authors.add(author)

        form = BookFormSingle(instance=book)

        self.assertQuerySetEqual(
            form.fields["authors"].queryset,
            [author],
            ordered=False,
        )
        self.assertNotIn(other_author, form.fields["authors"].queryset)

    def test_separa_autores_disponibles_y_asignados(self):
        departament = Departament.objects.create(name="Departamento")
        city = City.objects.create(name="Ciudad", departament=departament)
        author = Author.objects.create(
            first_name="MARY",
            last_name="SMITH",
            title="MS",
            born_departament=departament,
            born_city=city,
        )
        other_author = Author.objects.create(
            first_name="PATRICIA",
            last_name="JOHNSON",
            title="MS",
            born_departament=departament,
            born_city=city,
        )
        book = Book.objects.create(name="Libro", isbn="123")
        book.authors.add(author)

        form = BookForm(instance=book)

        self.assertQuerySetEqual(
            form.fields["authors"].queryset,
            [author, other_author],
            ordered=False,
        )

        rendered = form["authors"].as_widget()
        available = re.search(
            r'<select[^>]*data-author-available[^>]*>(.*?)</select>',
            rendered,
            re.DOTALL,
        )
        assigned = re.search(
            r'<select[^>]*data-author-assigned[^>]*>(.*?)</select>',
            rendered,
            re.DOTALL,
        )

        self.assertIsNotNone(available)
        self.assertIsNotNone(assigned)
        self.assertIn("PATRICIA JOHNSON", available.group(1))
        self.assertNotIn("MARY SMITH", available.group(1))
        self.assertIn("MARY SMITH", assigned.group(1))
        self.assertNotIn("PATRICIA JOHNSON", assigned.group(1))
