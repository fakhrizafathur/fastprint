from django.db import models

class Kategori(models.Model):
    id_kategori = models.AutoField(primary_key=True)
    nama_kategori = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.nama_kategori
    
    class Meta:
        verbose_name_plural = "Kategoris"
        ordering = ['nama_kategori']


class Status(models.Model):
    id_status = models.AutoField(primary_key=True)
    nama_status = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.nama_status
    
    class Meta:
        verbose_name_plural = "Statuses"
        ordering = ['nama_status']


class Produk(models.Model):
    id_produk = models.AutoField(primary_key=True)
    nama_produk = models.CharField(max_length=255)
    harga = models.DecimalField(max_digits=10, decimal_places=2)
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE, null=True, blank=True)
    status = models.ForeignKey(Status, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.nama_produk
    
    class Meta:
        ordering = ['-created_at']
