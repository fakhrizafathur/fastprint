from rest_framework import serializers
from .models import Kategori, Status, Produk


class KategoriSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kategori
        fields = ['id_kategori', 'nama_kategori']


class StatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Status
        fields = ['id_status', 'nama_status']


class ProdukSerializer(serializers.ModelSerializer):
    kategori = KategoriSerializer(read_only=True)
    status = StatusSerializer(read_only=True)
    kategori_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    status_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    
    class Meta:
        model = Produk
        fields = ['id_produk', 'nama_produk', 'harga', 'kategori', 'status', 
                  'kategori_id', 'status_id', 'created_at', 'updated_at']
        read_only_fields = ['id_produk', 'created_at', 'updated_at']
    
    def validate_nama_produk(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Nama produk harus diisi")
        return value
    
    def validate_harga(self, value):
        if value < 0:
            raise serializers.ValidationError("Harga harus berupa angka positif")
        return value
    
    def create(self, validated_data):
        kategori_id = validated_data.pop('kategori_id', None)
        status_id = validated_data.pop('status_id', None)
        
        produk = Produk.objects.create(**validated_data)
        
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
        return produk
    
    def update(self, instance, validated_data):
        kategori_id = validated_data.pop('kategori_id', None)
        status_id = validated_data.pop('status_id', None)
        
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        if kategori_id:
            try:
                instance.kategori = Kategori.objects.get(id_kategori=kategori_id)
            except Kategori.DoesNotExist:
                pass
        
        if status_id:
            try:
                instance.status = Status.objects.get(id_status=status_id)
            except Status.DoesNotExist:
                pass
        
        instance.save()
        return instance
