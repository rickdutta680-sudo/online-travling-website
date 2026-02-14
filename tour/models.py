from django.db import models

# Create your models here.
class Tourbook(models.Model):
	name=models.CharField(max_length=200)
	email=models.CharField(max_length=200)
	phone=models.CharField(max_length=200)
	tour_name=models.CharField(max_length=200)
	price=models.CharField(max_length=200)
	address=models.CharField(max_length=200)
	class Meta:
		db_table='Tourbook'
	def __str__(self):
		return self.name

class Package(models.Model):
	image=models.ImageField(upload_to='package/')
	name=models.CharField(max_length=200)
	time=models.CharField(max_length=200)
	price=models.CharField(max_length=200)
	class Meta:
		db_table='Package'
	def __str__(self):
		return self.name


	
