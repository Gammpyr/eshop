from rest_framework.routers import DefaultRouter

from eshop import views
from eshop.apps import EshopConfig

app_name = EshopConfig.name

router = DefaultRouter()
router.register(r"suppliers", views.SupplierViewSet, basename="suppliers")
router.register(r"products", views.ProductViewSet, basename="products")
# router.register(r"contacts", views.ContactViewSet, basename="contacts")

urlpatterns = [

] + router.urls