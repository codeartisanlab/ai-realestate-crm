from rest_framework import viewsets
from .models import Property, Lead
from .serializers import PropertySerializer, LeadSerializer


from django.contrib.auth.models import User
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from .models import UserProfile


from .ai_utils import match_properties, generate_description, score_lead

@api_view(['POST'])
def ai_match_properties(request):
    query = request.data.get('query', '')
    props = Property.objects.filter(is_available=True)
    matches = match_properties(query, props)
    return Response(matches)

@api_view(['POST'])
def ai_generate_description(request):
    d = request.data
    desc = generate_description(d.get('title'), d.get('location'), d.get('bedrooms'), d.get('amenities'))
    return Response({'description': desc})

@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    username = request.data.get('username')
    password = request.data.get('password')
    role = request.data.get('role', 'buyer')

    if User.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'}, status=400)

    user = User.objects.create_user(username=username, password=password)
    UserProfile.objects.create(user=user, role=role)
    return Response({'message': 'User created successfully'}, status=201)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def current_user(request):
    role = getattr(request.user.profile, 'role', 'buyer') if hasattr(request.user, 'profile') else 'agent'
    return Response({'id': request.user.id, 'username': request.user.username, 'role': role})

class PropertyViewSet(viewsets.ModelViewSet):
    queryset = Property.objects.all().order_by('-created_at')
    serializer_class = PropertySerializer

class LeadViewSet(viewsets.ModelViewSet):
    queryset = Lead.objects.all().order_by('-created_at')
    serializer_class = LeadSerializer

    def perform_create(self, serializer):
        inquiry = self.request.data.get('inquiry_text', '')
        ai_result = score_lead(inquiry)
        serializer.save(ai_score=ai_result.get('score', 'Warm'), ai_summary=ai_result.get('summary', ''))