from rest_framework.generics import ListAPIView
from .models import Product
from .serializers import ProductSerializer

class ProductListAPIView(ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        queryset = Product.objects.all()
        params = self.request.query_params
        if params.get('category'):
            queryset = queryset.filter(category_id=params.get('category'))

        if params.get('min_price'):
            queryset = queryset.filter(price__gte=params.get('min_price'))

        if params.get('max_price'):
            queryset = queryset.filter(price__lte=params.get('max_price'))

        if params.get('search'):
            queryset = queryset.filter(
                title__icontains=params.get('search')
            )

        if params.get('ordering'):
            queryset = queryset.order_by(params.get('ordering'))

        return queryset
