
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.db import transaction
from django.db.models import Q, Count

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from rest_framework_simplejwt.tokens import RefreshToken

from .models import KBEntry, QueryLog
from .serializers import (
    RegisterSerializer,
    LoginSerializer,
    KBQuerySerializer
)
from .permissions import IsAdminUser


class RegisterView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        serializer = RegisterSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        username = serializer.validated_data['username']
        password = serializer.validated_data['password']
        company_name = serializer.validated_data['company_name']
        email = serializer.validated_data['email']

        if User.objects.filter(username=username).exists():
            return Response(
                {"error": "Username already exists"},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )

        # Company is automatically created by the signal.
        company = user.company
        company.company_name = company_name
        company.save()

        refresh = RefreshToken.for_user(user)

        return Response({
            "username": user.username,
            "company_name": company.company_name,
            "api_key": company.api_key,
            "access": str(refresh.access_token)
        }, status=status.HTTP_201_CREATED)


class LoginView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        serializer = LoginSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        user = authenticate(
            username=username,
            password=password
        )

        if user is None:
            return Response(
                {"error": "Invalid username or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        refresh = RefreshToken.for_user(user)

        return Response({
            "access": str(refresh.access_token),
            "company_name": user.company.company_name,
            "api_key": user.company.api_key
        }, status=status.HTTP_200_OK)


class KBQueryView(APIView):

    def post(self, request):

        serializer = KBQuerySerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        search_term = serializer.validated_data['search'].strip()

        if not search_term:
            return Response(
                {"error": "Search cannot be blank"},
                status=status.HTTP_400_BAD_REQUEST
            )

        company = request.user.company

        with transaction.atomic():

            results = KBEntry.objects.filter(
                Q(question__icontains=search_term) |
                Q(answer__icontains=search_term)
            )

            results_count = results.count()

            QueryLog.objects.create(
                company=company,
                search_term=search_term,
                results_count=results_count
            )

            data = [
                {
                    "id": entry.id,
                    "question": entry.question,
                    "answer": entry.answer,
                    "category": entry.category
                }
                for entry in results
            ]

        return Response({
            "search": search_term,
            "count": results_count,
            "results": data
        }, status=status.HTTP_200_OK)


class UsageSummaryView(APIView):

    permission_classes = [IsAdminUser]

    def get(self, request):

        total_queries = QueryLog.objects.aggregate(
            total=Count('id')
        )['total']

        active_companies = QueryLog.objects.values(
            'company'
        ).distinct().count()

        top_search_terms = (
            QueryLog.objects
            .values('search_term')
            .annotate(count=Count('id'))
            .order_by('-count')[:5]
        )

        return Response({
            "total_queries": total_queries,
            "active_companies": active_companies,
            "top_search_terms": list(top_search_terms)
        }, status=status.HTTP_200_OK)
