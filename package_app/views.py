from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Package
from .serializers import PackageSerializer
from warehouse.models import Warehouse
from rest_framework import status


@api_view(["POST"])
def add_package(request):
    try:
        package_id = request.data.get("package_id")
        warehouse_id = request.data.get("warehouse_id" )
        destination_x = request.data.get( "destination_x")
        destination_y = request.data.get( "destination_y")
        
        # Validation Check
        if not package_id:
            return Response(
              {
                "status": 400,
                "message":"Package id is required",
                "success_message":"Please fill the package id"
              },
                status=status.HTTP_200_OK
              )
        
        # Filter Check
        try:
            warehouse_obj = Warehouse.objects.get( warehouse_id=warehouse_id)
        except Warehouse.DoesNotExist:
            return Response(
              {
                "status": 404,
                "message": "Warehouse not found",
                "success_message":"Warehouse Required"
              },
              status=status.HTTP_200_OK
            )

      #  Data Created
        package_obj = Package.objects.create(
            package_id=package_id,
            warehouse=warehouse_obj,
            destination_x=destination_x,
            destination_y=destination_y
        )

        serializer = PackageSerializer(package_obj)

        return Response(
          {
            "status": 201,
            "message": "Package added successfully",
            "success_message":"Package created",
            "data": serializer.data
          }, 
          status=status.HTTP_200_OK
        )

    except Exception as e:
        return Response(
          {
            "status": 500,
            "message":"Package not added",
            "success_message":"Somthing went wrong",
            "error": str(e)
          },
            status=status.HTTP_200_OK
        )