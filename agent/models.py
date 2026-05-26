from django.db import models

# Create your models here.

class Agent(models.Model):
  agent_id=models.CharField(max_length=255,unique=True)
  x_coordinate = models.FloatField()
  y_coordinate = models.FloatField()
  total_distance=models.FloatField(default=0)
  packages_delivered=models.IntegerField(default=0)
  status = models.IntegerField(default=1)
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)
  
  class Meta:
    db_table = "a_agent"

  def __str__(self):
    return self.agent_id