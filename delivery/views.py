from rest_framework.decorators import api_view
from rest_framework.response import Response
from package_app.models import Package
from agent.models import Agent
from .utils import calculate_distance
import json
from rest_framework import status
from warehouse.models import Warehouse
from agent.models import Agent
from package_app.models import Package


@api_view(["POST"])
def run_delivery(request):
  try:
    packages=Package.objects.all()
    report={}
    Agent.objects.all().update(total_distance=0,packages_delivered=0)
    
    for package in packages:
      warehouse_location=(
        package.warehouse.x_coordinate,
        package.warehouse.y_coordinate
      )
      
      nearest_agent=None
      
      minimum_distance=float('inf')
      
      
      agents=Agent.objects.all()
      
      for agent in agents:
        agent_location=(
          agent.x_coordinate,
          agent.y_coordinate
        )
        
        distance=calculate_distance(
          agent_location,
          warehouse_location
        )
        
        if distance<minimum_distance:
          minimum_distance=distance
          nearest_agent=agent
    
    package.assigned_agent=nearest_agent
    package.delivered=1
    package.save()
    
    destination=(
      package.destination_x,
      package.destination_y
    ) 
    
    delivered_distance=calculate_distance(
      warehouse_location,
      destination
    )  
    
    total_distance=(
      minimum_distance + delivered_distance
    )  
    
    nearest_agent.total_distance+=(total_distance)
    
    nearest_agent.packages_delivered+=1
    
    nearest_agent.save()
    
    best_agent=None
    
    best_efficiency=float('inf')
    
    agents=Agent.objects.all()
    for agent in agents:
      if agent.packages_delivered>0:
        efficiency=round(agent.total_distance/agent.packages_delivered,2)
      else:
        efficiency=0
      report[agent.agent_id]={
        "packages_delivered":agent.packages_delivered,
        "total_distance":round(agent.total_distance,2),
        "efficiency":efficiency
      }  
      
      if (efficiency<best_efficiency and efficiency!=0):
        best_efficiency=efficiency
        best_agent=agent.agent_id
    
    report["best_agent"]=best_agent
    
    with open("report.json","w") as file:
      json.dump(report,file,indent=4) 
    
    return Response(
      {
        "status":200,
        "message":"Delivery simulation completed",
        "success_message":"Simulation done",
        "data":report
      },
      status=status.HTTP_200_OK
    )  
  
  except Exception as e:
        return Response({
            "status": 500,
            "message":"Simulation failed",
            "success_message":"Somthing went wrong",
            "error": str(e)
        },
        status=status.HTTP_200_OK
      )


@api_view(["POST"])
def upload_json(request):
    try:
        json_file = request.FILES.get("file")

        if not json_file:
            return Response({
                "status": 400,
                "message": "JSON file is required",
                "success_message":"Json required",
            }, status=status.HTTP_200_OK)
                            

        data = json.load(json_file)

        # warehouses
        warehouses = data.get("warehouses")

        if isinstance(warehouses, dict):

            for key, value in warehouses.items():

                Warehouse.objects.create(

                    warehouse_id=key,

                    x_coordinate=value[0],

                    y_coordinate=value[1]
                )

        else:

            for warehouse in warehouses:

                Warehouse.objects.create(

                    warehouse_id=warehouse["id"],

                    x_coordinate=warehouse["location"][0],

                    y_coordinate=warehouse["location"][1]
                )

        # agents
        agents = data.get("agents")

        if isinstance(agents, dict):

            for key, value in agents.items():

                Agent.objects.create(

                    agent_id=key,

                    x_coordinate=value[0],

                    y_coordinate=value[1]
                )

        else:

            for agent in agents:

                Agent.objects.create(

                    agent_id=agent["id"],

                    x_coordinate=agent["location"][0],

                    y_coordinate=agent["location"][1]
                )

        # packages
        packages = data.get("packages")

        for package in packages:

            warehouse_id = (
                package.get("warehouse")
                or
                package.get("warehouse_id")
            )

            warehouse_obj = Warehouse.objects.get(
                warehouse_id=warehouse_id
            )

            Package.objects.create(

                package_id=package["id"],

                warehouse=warehouse_obj,

                destination_x=package["destination"][0],

                destination_y=package["destination"][1]
            )

        return Response({
            "status": 200,
            "message":"JSON uploaded successfully",
            "success_message":"JSON uploaded"

        }, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({
            "status": 500,
            "message":"JSON upload failed",
            "success_message":"Somthing went wrong",
            "error": str(e)

        }, status=status.HTTP_200_OK)