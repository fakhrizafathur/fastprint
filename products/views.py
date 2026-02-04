from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse
from django.contrib import messages
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Produk, Kategori, Status
from .serializers import ProdukSerializer, KategoriSerializer, StatusSerializer
from .services import save_products_from_api


class KategoriViewSet(viewsets.ModelViewSet):
    queryset = Kategori.objects.all()
    serializer_class = KategoriSerializer


class StatusViewSet(viewsets.ModelViewSet):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer


class ProdukViewSet(viewsets.ModelViewSet):
    serializer_class = ProdukSerializer
    
    def get_queryset(self):
        queryset = Produk.objects.all()
        
        # Filter by status if provided
        status_id = self.request.query_params.get('status_id')
        if status_id:
            queryset = queryset.filter(status_id=status_id)
        
        # Filter by kategori if provided
        kategori_id = self.request.query_params.get('kategori_id')
        if kategori_id:
            queryset = queryset.filter(kategori_id=kategori_id)
        
        # Filter by nama if provided
        search = self.request.query_params.get('search')
        if search:
            queryset = queryset.filter(nama_produk__icontains=search)
        
        return queryset
    
    @action(detail=False, methods=['post'])
    def sync_from_api(self, request):
        """Fetch and save products from external API"""
        result = save_products_from_api()
        return Response(result, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def sellable(self, request):
        """Get only products with 'bisa dijual' status"""
        try:
            sellable_status = Status.objects.get(nama_status__iexact='bisa dijual')
            queryset = Produk.objects.filter(status=sellable_status)
            serializer = self.get_serializer(queryset, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Status.DoesNotExist:
            return Response(
                {"message": "Status 'bisa dijual' tidak ditemukan"},
                status=status.HTTP_404_NOT_FOUND
            )


def product_list(request):
    """Display all products with filter options and pagination"""
    products = Produk.objects.all()
    categories = Kategori.objects.all()
    statuses = Status.objects.all()
    
    # Filter
    status_filter = request.GET.get('status')
    if status_filter:
        products = products.filter(status_id=status_filter)
    
    kategori_filter = request.GET.get('kategori')
    if kategori_filter:
        products = products.filter(kategori_id=kategori_filter)
    
    search = request.GET.get('search')
    if search:
        products = products.filter(nama_produk__icontains=search)
    
    # Sorting
    products = products.order_by('-id_produk')
    
    # Pagination
    paginator = Paginator(products, 10)  # 10 products per page
    page = request.GET.get('page')
    try:
        products = paginator.page(page)
    except PageNotAnInteger:
        products = paginator.page(1)
    except EmptyPage:
        products = paginator.page(paginator.num_pages)
    
    context = {
        'products': products,
        'categories': categories,
        'statuses': statuses,
        'selected_status': status_filter,
        'selected_kategori': kategori_filter,
        'search_query': search or ''
    }
    return render(request, 'products/product_list.html', context)


def product_sellable(request):
    """Display only sellable products with pagination"""
    try:
        sellable_status = Status.objects.get(nama_status__iexact='bisa dijual')
        products = Produk.objects.filter(status=sellable_status)
    except Status.DoesNotExist:
        products = Produk.objects.none()
    
    categories = Kategori.objects.all()
    
    kategori_filter = request.GET.get('kategori')
    if kategori_filter:
        products = products.filter(kategori_id=kategori_filter)
    
    search = request.GET.get('search')
    if search:
        products = products.filter(nama_produk__icontains=search)
    
    # Sorting
    products = products.order_by('-id_produk')
    
    # Pagination
    paginator = Paginator(products, 10)  # 10 products per page
    page = request.GET.get('page')
    try:
        products = paginator.page(page)
    except PageNotAnInteger:
        products = paginator.page(1)
    except EmptyPage:
        products = paginator.page(paginator.num_pages)
    
    context = {
        'products': products,
        'categories': categories,
        'selected_kategori': kategori_filter,
        'search_query': search or ''
    }
    return render(request, 'products/product_sellable.html', context)


def product_create(request):
    """Create new product"""
    if request.method == 'POST':
        errors = {}
        
        nama_produk = request.POST.get('nama_produk', '').strip()
        harga_str = request.POST.get('harga', '').strip()
        kategori_id = request.POST.get('kategori')
        status_id = request.POST.get('status')
        
        # Validation
        if not nama_produk:
            errors['nama_produk'] = 'Nama produk harus diisi'
        
        if not harga_str:
            errors['harga'] = 'Harga harus diisi'
        else:
            try:
                harga = float(harga_str)
                if harga < 0:
                    errors['harga'] = 'Harga harus berupa angka positif'
            except ValueError:
                errors['harga'] = 'Harga harus berupa angka'
        
        if errors:
            categories = Kategori.objects.all()
            statuses = Status.objects.all()
            context = {
                'errors': errors,
                'form_data': request.POST,
                'categories': categories,
                'statuses': statuses
            }
            return render(request, 'products/product_form.html', context)
        
        # Create product
        try:
            harga = float(harga_str)
            produk = Produk.objects.create(
                nama_produk=nama_produk,
                harga=harga
            )
            
            if kategori_id:
                try:
                    produk.kategori = Kategori.objects.get(id_kategori=kategori_id)
                except Kategori.DoesNotExist:
                    pass
            
            if status_id:
                try:
                    produk.status = Status.objects.get(id_status=status_id)
                except Status.DoesNotExist:
                    pass
            
            produk.save()
            messages.success(request, 'Produk berhasil ditambahkan')
            return redirect('products:product_list')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    
    categories = Kategori.objects.all()
    statuses = Status.objects.all()
    context = {
        'categories': categories,
        'statuses': statuses,
        'is_create': True
    }
    return render(request, 'products/product_form.html', context)


def product_edit(request, pk):
    """Edit existing product"""
    produk = get_object_or_404(Produk, id_produk=pk)
    
    if request.method == 'POST':
        errors = {}
        
        nama_produk = request.POST.get('nama_produk', '').strip()
        harga_str = request.POST.get('harga', '').strip()
        kategori_id = request.POST.get('kategori')
        status_id = request.POST.get('status')
        
        # Validation
        if not nama_produk:
            errors['nama_produk'] = 'Nama produk harus diisi'
        
        if not harga_str:
            errors['harga'] = 'Harga harus diisi'
        else:
            try:
                harga = float(harga_str)
                if harga < 0:
                    errors['harga'] = 'Harga harus berupa angka positif'
            except ValueError:
                errors['harga'] = 'Harga harus berupa angka'
        
        if errors:
            categories = Kategori.objects.all()
            statuses = Status.objects.all()
            context = {
                'produk': produk,
                'errors': errors,
                'form_data': request.POST,
                'categories': categories,
                'statuses': statuses
            }
            return render(request, 'products/product_form.html', context)
        
        # Update product
        try:
            produk.nama_produk = nama_produk
            produk.harga = float(harga_str)
            
            if kategori_id:
                try:
                    produk.kategori = Kategori.objects.get(id_kategori=kategori_id)
                except Kategori.DoesNotExist:
                    pass
            else:
                produk.kategori = None
            
            if status_id:
                try:
                    produk.status = Status.objects.get(id_status=status_id)
                except Status.DoesNotExist:
                    pass
            else:
                produk.status = None
            
            produk.save()
            messages.success(request, 'Produk berhasil diperbarui')
            return redirect('products:product_list')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    
    categories = Kategori.objects.all()
    statuses = Status.objects.all()
    context = {
        'produk': produk,
        'categories': categories,
        'statuses': statuses,
        'is_create': False
    }
    return render(request, 'products/product_form.html', context)


@require_http_methods(["POST"])
def product_delete(request, pk):
    """Delete product"""
    produk = get_object_or_404(Produk, id_produk=pk)
    produk.delete()
    messages.success(request, 'Produk berhasil dihapus')
    return redirect('products:product_list')


def sync_products(request):
    """Sync products from API"""
    if request.method == 'POST':
        result = save_products_from_api()
        if result['status'] == 'success':
            messages.success(request, result['message'])
        else:
            messages.error(request, result['message'])
    return redirect('products:product_list')

