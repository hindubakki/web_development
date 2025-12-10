from rest_framework import APIView  # type: ignore
from rest_framework.response import Response  # type: ignore

class ReportCreateView(APIView):
    def post(self, request):
        return Response({"message": "Report submitted successfully"}, status=201)