from django.urls import path
from .views import (
    CreateOrderAPI,
    InitialPaymentAPI,
    ConfirmPaymentAPI,
    OrderListAPI,
)

urlpatterns = [
    path("orders/create/", CreateOrderAPI.as_view()),
    path("orders/<int:order_id>/initiate-payment/", InitialPaymentAPI.as_view()),
    path("orders/<int:order_id>/confirm-payment/", ConfirmPaymentAPI.as_view()),
    path("orders/", OrderListAPI.as_view(), name="order-list"),

]
