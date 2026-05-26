from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import WarehouseSerializer
from .models import Warehouse
from rest_framework import status

@api_view(['POST'])
def add_warehouse(request):
  try:
    warehouse_id=request.data.get("warehouse_id")
    x_coordinate=request.data.get("x_coordinate")
    y_coordinate=request.data.get("y_coordinate")
    
    # Validation
    if  not warehouse_id:
      return Response(
        {
          "status":400,
          "message":"Warehouse is required",
          "success_message":"Please provide a warehouse id"
        },
        status=status.HTTP_200_OK 
      )
    
    # Filter id 
    if Warehouse.objects.filter(warehouse_id=warehouse_id).exists():
       return Response(
                {
                    "status": 400,
                    "message": "Warehouse already exists",
                    "success_message": "Duplicate warehouse id."
                },
                status=status.HTTP_200_OK
            )  
    
    # Create a data
    warehouse_obj=Warehouse.objects.create(
      warehouse_id=warehouse_id,
      x_coordinate=x_coordinate,
      y_coordinate=y_coordinate
    ) 
    
    # Serializder Check
    serializer=WarehouseSerializer(
      warehouse_obj
    )
    
    return Response(
      {
        "status":201,
        "message":"Warehouse added successfully",
        "success_message":"Warehouse created",
        "data":serializer.data
      },
      status=status.HTTP_200_OK
    )
  
  except Exception as e:
    return Response(
      {
        "status":500,
        "message":"Warehouse not addedd",
        "success_message":"Somthing went wrong",
        "error":str(e)
      },
      status=status.HTTP_200_OK
    )  
      
    
    
  