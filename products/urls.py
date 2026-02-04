from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'api/kategori', views.KategoriViewSet, basename='api-kategori')
router.register(r'api/status', views.StatusViewSet, basename='api-status')
router.register(r'api/produk', views.ProdukViewSet, basename='api-produk')

app_name = 'products'

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('sellable/', views.product_sellable, name='product_sellable'),
    path('create/', views.product_create, name='product_create'),
    path('<int:pk>/edit/', views.product_edit, name='product_edit'),
    path('<int:pk>/delete/', views.product_delete, name='product_delete'),
    path('sync/', views.sync_products, name='sync_products'),
    path('', include(router.urls)),
]
