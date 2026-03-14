from django.contrib import admin
from django.urls import path, include
from calculator import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('1/', include('teset.urls')),       # first app
    path('2/', include('employee.urls')),
    path('3/', include('captchaapp.urls')),
    path('4/',include('calculator.urls')), 
    path("magazine/", include("magazine.urls")), 
    path('', include('carsapp.urls')),
    path('', include('studentapp.urls')),
path('', include('groceryapp.urls')),
path('company/', include('company.urls')),
path('directory/', include('directory.urls')),
    path('institutes/', include('institutes.urls')),

 # new app at /2/
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

