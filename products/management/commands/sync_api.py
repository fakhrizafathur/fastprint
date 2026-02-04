from django.core.management.base import BaseCommand
from products.services import save_products_from_api


class Command(BaseCommand):
    help = 'Sync products from external API'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('🔄 Starting API sync...'))
        
        result = save_products_from_api()
        
        if result['status'] == 'success':
            self.stdout.write(
                self.style.SUCCESS(f'✅ Berhasil menyimpan {result["saved"]} produk')
            )
            if result['errors'] > 0:
                self.stdout.write(
                    self.style.WARNING(f'⚠️ {result["errors"]} produk gagal disimpan')
                )
        else:
            self.stdout.write(
                self.style.ERROR(f'❌ Error: {result["message"]}')
            )
