from rest_framework.views import APIView

from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication, SessionAuthentication
from rest_framework.filters import OrderingFilter, SearchFilter
from django_filters.rest_framework import DjangoFilterBackend

from .models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer
from .permissions import IsManagerOrReadOnly

from datetime import datetime

class MenuListAPI(APIView):
    permission_classes = [IsManagerOrReadOnly]
    authentication_classes = [SessionAuthentication, TokenAuthentication]

    def get(self, request):
        queryset = Menu.objects.all()
        
        class FilterConfig:
            filterset_fields = ['price']
            search_fields = ['name', 'menu_item_description']
            ordering_fields = ['name', 'price', 'menu_item_description']

        config = FilterConfig()
        queryset = DjangoFilterBackend().filter_queryset(request, queryset, config)
        queryset = SearchFilter().filter_queryset(request, queryset, config)
        queryset = OrderingFilter().filter_queryset(request, queryset, config)
        
        serializer = MenuSerializer(queryset, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MenuSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request):
        item_id = request.data.get('id')
        if not item_id:
            return Response({"error": "Need ID"}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            menu_item = Menu.objects.get(id=item_id)
        except Menu.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = MenuSerializer(menu_item, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MenuItemAPI(APIView):
    permission_classes = [IsManagerOrReadOnly]
    authentication_classes = [SessionAuthentication, TokenAuthentication]

    def get(self, request, pk):
        try:
            menu_item = Menu.objects.get(pk=pk)
        except Menu.DoesNotExist:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = MenuSerializer(menu_item)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, pk):
        try:
            menu_item = Menu.objects.get(pk=pk)
        except Menu.DoesNotExist:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = MenuSerializer(menu_item, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        try:
            menu_item = Menu.objects.get(pk=pk)
        except Menu.DoesNotExist:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        
        menu_item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class BookingAPI(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [SessionAuthentication, TokenAuthentication] 

    def get(self, request):
        date = request.GET.get('date', datetime.today().date())
        is_privileged_user = request.user.is_staff or request.user.is_superuser
        
        if is_privileged_user:
            bookings = Booking.objects.filter(reservation_date=date)
        else:
            bookings = Booking.objects.filter(reservation_date=date, user=request.user)
        
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data.copy()
        
        if 'display_name' not in data or not data['display_name'].strip():
            data['display_name'] = request.user.username
             
        serializer = BookingSerializer(data=data)
        
        if serializer.is_valid():
            valid_data = serializer.validated_data
            
            exist = Booking.objects.filter(
                reservation_date=valid_data.get('reservation_date'),
                reservation_slot=valid_data.get('reservation_slot')
            ).exists()

            if not exist:
                serializer.save(user=request.user)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            else:
                return Response({'message': 'Slot already booked for this day!'}, status=status.HTTP_400_BAD_REQUEST)
        
        return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

class ManagerBookingAPI(APIView):
    permission_classes = [IsManagerOrReadOnly]
    authentication_classes = [SessionAuthentication, TokenAuthentication]

    def get(self, request):
        date = request.GET.get('date', datetime.today().date())
        bookings = Booking.objects.filter(reservation_date=date)
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
