from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import UserInfo
from .serializers import UserInfoSerializer

class Step1View(APIView):
    def post(self, request):
        name = request.data.get("name")
        email = request.data.get("email")

        if not name or not email:
            return Response({"error": "Name va Email kerak"}, status=status.HTTP_400_BAD_REQUEST)

        # session ga saqlaymiz
        request.session['name'] = name
        request.session['email'] = email

        return Response({"message": "Step 1 ok"})


class Step2View(APIView):
    def post(self, request):
        if 'name' not in request.session or 'email' not in request.session:
            return Response({"error": "Step 1 ni bajaring"}, status=status.HTTP_400_BAD_REQUEST)

        phone = request.data.get("phone")
        if not phone:
            return Response({"error": "Phone kerak"}, status=status.HTTP_400_BAD_REQUEST)

        request.session['phone'] = phone
        return Response({"message": "Step 2 ok"})


class Step3View(APIView):
    def post(self, request):
        if 'phone' not in request.session:
            return Response({"error": "Step 2 ni bajaring"}, status=status.HTTP_400_BAD_REQUEST)

        address = request.data.get("address")
        if not address:
            return Response({"error": "Address kerak"}, status=status.HTTP_400_BAD_REQUEST)

        # Barcha session ma’lumotlarini yig‘amiz
        data = {
            "name": request.session.get("name"),
            "email": request.session.get("email"),
            "phone": request.session.get("phone"),
            "address": address,
        }

        serializer = UserInfoSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            # session tozalash
            request.session.flush()
            return Response({"message": "Ma'lumotlar saqlandi", "data": serializer.data})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
