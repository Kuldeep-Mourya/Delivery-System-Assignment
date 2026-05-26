from django.db import models
from warehouse.models import Warehouse
from agent.models import Agent


class Package(models.Model):
    package_id = models.CharField( max_length=255,  unique=True)
    warehouse = models.ForeignKey( Warehouse, on_delete=models.CASCADE )
    assigned_agent = models.ForeignKey( Agent, on_delete=models.SET_NULL, null=True, blank=True)
    destination_x = models.FloatField()
    destination_y = models.FloatField()
    delivered = models.IntegerField(default=0)
    status = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "a_package"

    def __str__(self):
        return self.package_id