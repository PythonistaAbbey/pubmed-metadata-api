from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['POST'])
def fetch_articles(request):
    query = request.data.get("query", "")
    return Response({"message": f"You searched for: {query}"})
