"""
URL configuration for E_commerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path , include
from drf_spectacular.utils import extend_schema , extend_schema_view
from rest_framework_simplejwt.views import TokenObtainPairView , TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from django.conf import settings
from django.conf.urls.static import static



from django.conf.urls.static import static
from django.conf import settings

api_patterns = [
    path('v1/users/token/' , extend_schema_view(
        post=extend_schema(
            tags=['Users/Auth'],
            summary="Token",
            request={
                'application/json':{
                    'type':'object',
                    'properties':{
                        'email':{'type':'string', 'example':'m@m.com'},
                        'password':{'type':'string', 'example':'12345678'}
                    }
                }
            }
        ))(TokenObtainPairView.as_view()) , name='token_obtain_pair'),
    path('v1/users/token/refresh/' , extend_schema_view(post=extend_schema(tags=['Users/Auth'], summary="Refresh Token"))(TokenRefreshView.as_view()) , name='token_refresh'),
    path('v1/' , include('user.urls.v1') ),
    path('v1/' , include('order.urls.v1') ),
    path('v1/' , include('product.urls.v1') ),
    
]

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('api/' , include(api_patterns)),
    path('', include('django_prometheus.urls')),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),

]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
