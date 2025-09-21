from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Product, StockMovement
from .forms import ProductForm, StockInForm, StockOutForm

class ProductListView(ListView):
    model = Product
    template_name = 'inventory/product_list.html'

class ProductDetailView(DetailView):
    model = Product
    template_name = 'inventory/product_detail.html'

class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'inventory/product_form.html'
    success_url = reverse_lazy('product_list')

class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'inventory/product_form.html'
    success_url = reverse_lazy('product_list')

class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'inventory/product_confirm_delete.html'
    success_url = reverse_lazy('product_list')

# Views for Stock Management
class StockInView(CreateView):
    model = StockMovement
    form_class = StockInForm
    template_name = 'inventory/stock_form.html'
    success_url = reverse_lazy('product_list')

    def form_valid(self, form):
        # Update the product's stock count
        movement = form.save(commit=False)
        product = movement.product
        product.current_stock += movement.quantity
        product.save()
        movement.save()
        return super().form_valid(form)

class StockOutView(CreateView):
    model = StockMovement
    form_class = StockOutForm
    template_name = 'inventory/stock_form.html'
    success_url = reverse_lazy('product_list')

    def form_valid(self, form):
        # Update the product's stock count
        movement = form.save(commit=False)
        product = movement.product
        product.current_stock -= movement.quantity
        product.save()
        movement.save()
        return super().form_valid(form)