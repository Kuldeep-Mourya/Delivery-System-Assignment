from django.db import models


class Warehouse(models.Model):

    warehouse_id = models.CharField(max_length=255,unique=True)

    x_coordinate = models.FloatField()

    y_coordinate = models.FloatField()

    status = models.IntegerField(default=1)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
      db_table = "a_warehouse"

    def __str__(self):
      return self.warehouse_id