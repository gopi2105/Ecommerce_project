from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("",views.home,name="home"),
    path("register",views.register,name="register"),
    path("collections",views.collections,name="collections"),
    path("collections/<str:name>",views.collectionsview,name="collectionsview"),
    path("collections/<str:Cname>/<str:Pname>",views.product_details,name="product_details"),


]

if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)