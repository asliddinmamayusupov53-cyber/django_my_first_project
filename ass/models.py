from django.db import models

class kitob(models.Model):
    nomi = models.CharField(max_length=150)
    muallifi = models.CharField(max_length=150)
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    sana = models.DateTimeField(auto_now=True)

    def __str__(self):
       return self.nomi


class person(models.Model):
    fullname = models.CharField(max_length=150)
    age = models.DecimalField(max_digits=10, decimal_places=0)


    def __str__(self):
        return self.fullname

class car(models.Model):
    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
       return self.name


class occupetion(models.Model):
    nomi = models.CharField(max_length=150)
    maqsad = models.CharField(max_length=150)
    maoshi = models.DecimalField(max_digits=10, decimal_places=2)
    libosi = models.CharField(max_length=150)
    korxonasi= models.CharField(max_length=150)

    def __str__(self):
       return self.nomi



class Telephone(models.Model):
    model = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    image = models.ImageField(upload_to='telephones/')
    description = models.TextField()
    ram = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.model