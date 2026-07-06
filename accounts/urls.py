from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView, # Login → access+refresh
    TokenRefreshView,   # Refresh → yangi access
    TokenBlacklistView, # Logout → blacklist
)

urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view()),
    path('api/token/refresh/', TokenRefreshView.as_view()),
    path('api/token/blacklist/', TokenBlacklistView.as_view()),
]