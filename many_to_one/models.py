from django.db import models 

class ClassRoom(models.Model):
    name = models.CharField(max_length=20, unique=True)
    room_number = models.IntegerField(unique=True)
    
    def __str__(self):
        return self.name
    
    
class Student2(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField()
    roll_number = models.IntegerField()
    classroom = models.ForeignKey('ClassRoom', on_delete=models.DO_NOTHING)
    
    def __str__(self):
        return self.name