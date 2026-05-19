from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=255)
    description = models.CharField(max_length=255, help_text="faqat dars haqida maulomot yozing !!!")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = 'Dars  '
        verbose_name_plural = 'Dars  '
        ordering = ['name']


class Student(models.Model):
    first_name =  models.CharField(max_length=255, help_text='Ism kiriting')
    last_name = models.CharField(max_length=255, help_text='Ixtiyoriy', blank=True)
    number = models.CharField(max_length=20, blank=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='students')

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

    class Meta:
        verbose_name = 'Oquvchi  '
        verbose_name_plural = 'Oquvchi '
        ordering =  ['course', 'first_name']


