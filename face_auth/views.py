from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import FaceAuthAttempt, FaceAuthSettings, FaceEncoding
from .serializers import FaceAuthSettingsSerializer, FaceEncodingSerializer


class FaceEncodingListCreateView(generics.ListCreateAPIView):
    """List or create face encodings"""

    serializer_class = FaceEncodingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return FaceEncoding.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class FaceEncodingDetailView(generics.RetrieveDestroyAPIView):
    """Get or delete a face encoding"""

    serializer_class = FaceEncodingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return FaceEncoding.objects.filter(user=self.request.user)


class FaceVerifyView(APIView):
    """Verify a face against stored encodings"""

    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        # TODO: Implement face verification logic using MediaPipe
        return Response(
            {
                "verified": False,
                "message": "Face verification not yet implemented",
                "confidence": 0.0,
            }
        )


class FaceAuthSettingsView(generics.RetrieveUpdateAPIView):
    """Get or update face auth settings"""

    serializer_class = FaceAuthSettingsSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        settings, created = FaceAuthSettings.objects.get_or_create(
            user=self.request.user
        )
        return settings
