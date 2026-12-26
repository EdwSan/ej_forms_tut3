from django.db import models
#from django.utils import timezone

class Position(models.Model):
    position_name = models.CharField(max_length=200, blank=True, null=True)
    position_drecription = models.CharField(max_length=200, blank=True, null=True)
    def __str__(self):
        texto = '%s ' % (
                self.position_name
                )
        return texto 

# Create your models here.
class Employee(models.Model):
    genero = [
        ('Masculino', 'Masculino'),
        ('Femenino', 'Femenino'),
        ('Otro', 'Otro')
    ]
    emp_name = models.CharField(max_length=50, null=False, blank=False)
    emp_salary = models.IntegerField(null=False, blank=False)
    emp_score = models.FloatField(null=True, blank=True)
    is_employed = models.BooleanField(default=False, null=True, blank=True)
    #emp_telefone = models.CharField(max_length=13, null=True, blank=True)
    emp_joining_date = models.DateField(default=None, null=True, blank=True)
    emp_ending_date = models.DateTimeField(default=None, null=True, blank=True)
    emp_email = models.EmailField(null=True, blank=True)
    #emp_file = models.FileField(null=True, blank=True, upload_to='file_uploads/')
    #emp_image = models.ImageField(null=True, blank=True, upload_to='emp_profile_pics/')
    #emp_url = models.URLField(null=True, blank=True)
    emp_genero = models.CharField(choices=genero, null=True, blank=True, max_length=20)
    employee_positions = models.ManyToManyField(
        Position,
        through='Employee_Position',
    )

    # def save(self, *args, **kwargs):
    #     self.emp_joining_date = timezone.now()
    #     self.emp_ending_date = timezone.now()
    #     super().save(*args, **kwargs)

    def __str__(self):
        texto = '%s - %s - %s - %s - %s - %s - %s - %s' % (
                self.emp_name, self.emp_salary, 
                self.emp_score, self.is_employed,
                self.emp_joining_date, self.emp_ending_date,
                self.emp_email, 
                self.emp_genero)
        return texto 

class Employee_Position(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    position = models.ForeignKey(Position, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.employee} - {self.position}'

    class Meta:
        verbose_name = 'employee position'
        verbose_name_plural = 'employee positions'
        constraints = [
            models.UniqueConstraint(fields=['employee', 'position'], name='unique_employee_position')
        ]
