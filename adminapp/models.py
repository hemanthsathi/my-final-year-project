from django.db import models

# Create your models here.

class Upload_dataset_model(models.Model):
    user_id = models.AutoField(primary_key = True)
    Dataset = models.FileField(null=True)
    File_size = models.CharField(max_length = 100) 
    Date_Time = models.DateTimeField(auto_now = True)
    
    class Meta:
        db_table = 'upload_dataset'

#dataset
from django.db import models

class Dataset(models.Model):
    Power=models.FloatField(max_length=100)
    Current=models.FloatField(max_length=100)
    Temp=models.IntegerField(max_length=100)
    Status=models.IntegerField(max_length=100)

    def __str__(self):
        return f"Dataset {self.DS_ID}"

    from django.db import models




class KNN_ALGO(models.Model):
    XG_ID = models.AutoField(primary_key =True)
    Accuracy = models.TextField(max_length = 100)
    Precession = models.TextField(max_length = 100) 
    F1_Score = models.TextField(max_length = 100)
    Recall = models.TextField(max_length = 100)
    Name = models.TextField(max_length = 100)

class Meta:
    db_table ='KNN_algo'


class LGBM(models.Model):
    LGBM_ID = models.AutoField(primary_key = True)
    Accuracy = models.TextField(max_length = 100)
    Precession = models.TextField(max_length = 100) 
    F1_Score = models.TextField(max_length = 100)
    Recall = models.TextField(max_length = 100)
    Name = models.TextField(max_length = 100)
    
    class Meta:
        db_table = 'LGBM_algo'












