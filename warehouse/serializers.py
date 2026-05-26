from rest_framework import serializers
from .models import Warehouse

class WarehouseSerializer(serializers.ModelSerializer):
  class Meta:
    model=Warehouse
    fields=[
      "id",
      "warehouse_id",
      "x_coordinate",
      "y_coordinate",
      "status",
      "created_at",
      "updated_at"
    ]
    
    extra_kwargs={
      "warehouse_id":{"required":True},
      "x_coordinate":{"required":True},
      "y_coordinate":{"required":True}
    }