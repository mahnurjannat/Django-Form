from django.db import models

class InformationModel(models.Model):
    name=models.CharField(max_length=100,null=True)
    age=models.PositiveIntegerField(null=True)
    date=models.DateField(null=True)


    def __str__(self):
        return f'{self.name}-{self.age}'


class DepartmentModel(models.Model):
    name=models.CharField(max_length=100,null=True)
    description=models.TextField(null=True)

    def __str__(self):
        return self.name