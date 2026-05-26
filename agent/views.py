from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import AgentSerializer
from .models import Agent
from rest_framework import status

@api_view(["POST"])
def add_agent(request):

    try:

        agent_id = request.data.get("agent_id")
        x_coordinate = request.data.get("x_coordinate")
        y_coordinate = request.data.get("y_coordinate")
        
        # Validation
        if not agent_id:
          return Response(
              {
                "status": 400,
                "message":"Agent id is required",
                "success_message":"Agent Id is required",
              },
              status=status.HTTP_200_OK)
        
        
        # Filter Check
        if Agent.objects.filter(agent_id=agent_id).exists():
          return Response(
            {
                "status": 400,
                "message":"Agent already exists",
                "success_message":"Duplicate Id is required",
            },
            status=status.HTTP_200_OK)


      #  Data Create
        agent_obj = Agent.objects.create(
            agent_id=agent_id,
            x_coordinate=x_coordinate,
            y_coordinate=y_coordinate
        )

        serializer = AgentSerializer( agent_obj )

        return Response(
          {
            "status": 201,
            "message":"Agent added successfully",
            "success_message":"Agent Created",
            "data": serializer.data
          },
          status=status.HTTP_200_OK
        )

    except Exception as e:
        return Response(
          {
            "status": 500,
            "message":"Agent not added",
            "success_message":"Somthing went wrong",
            "error": str(e)
          },
            status=status.HTTP_200_OK
          )