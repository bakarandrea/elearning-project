from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from courses.views import CourseViewSet, LessonViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from courses.views import RegisterView


router = DefaultRouter()
router.register(r'courses', CourseViewSet)
router.register(r'lessons', LessonViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),

    # Register
    path('api/register/', RegisterView.as_view()),

    # Login
    path('api/login/', TokenObtainPairView.as_view()),
    path('api/refresh/', TokenRefreshView.as_view()),
]
