from django.shortcuts import render, get_object_or_404, redirect
from .models import Category, Product
from .forms import ReviewForm, Review
from django.views.generic import TemplateView, ListView
from django.contrib.auth.forms import UserCreationForm



class TestTemplateView(TemplateView):
    template_name = "main/test.html"

# def index(request):
#     category = request.GET.get('category', 'all')
#     products = Product.objects.filter(available=True)
#     categories = Category.objects.all()

#     if category != "all":
#         # ct = get_object_or_404(Category, slug=category)
#         products = products.filter(category__slug=category)

#     context = {
#         "products": products,
#         "categories": categories,
#         "category_select": category,
#     }
#     return render(request, 'main/index.html', context)


class ProductListView(ListView):
    model = Product
    template_name = "main/index.html"
    context_object_name = "products"
    extra_context = {"title": "Главная страница"}

    def get_queryset(self):
        self.category = self.request.GET.get("category", "all")
        products = Product.objects.filter(available=True)
        if (self.category != "all"):
            products = products.filter(category__slug=self.category)
        
        return products

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Главная страница"
        context["categories"] = Category.objects.all()
        context["category_select"] = self.category
        return context


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, available=True)
    reviews = product.reviews.order_by('-created_at')
    form = ReviewForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        review = form.save(commit=False)
        review.product = product
        review.save()
        return redirect('product_detail', slug=product.slug)

    return render(request, 'main/product_detail.html', {
        'product': product,
        'reviews': reviews,
        'form': form,
    })

def about(request):
    return render(request, 'main/about.html')


def contacts(request):
    return render(request, 'main/contacts.html')


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    
    context = {
        "form" : form
    }

    return render(request, "main/register.html", context)

def review(request):
    pass


def accounts_profile(request):
    return redirect('main')
