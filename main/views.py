from decimal import Decimal, InvalidOperation

from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Avg, Count, F, Max, Min, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import ListView, TemplateView

from order.models import Order, OrderItem

from .forms import Review, ReviewForm
from .models import Category, Product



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
        self.search = self.request.GET.get("search", "").strip()
        self.min_price = self.request.GET.get("min_price", "").strip()
        self.max_price = self.request.GET.get("max_price", "").strip()

        products = Product.objects.select_related("category").filter(available=True)
        if self.category != "all":
            products = products.filter(category__slug=self.category)

        if self.search:
            products = products.filter(
                Q(name__icontains=self.search)
                | Q(description__icontains=self.search)
                | Q(category__name__icontains=self.search)
            )

        if self.min_price:
            try:
                products = products.filter(price__gte=Decimal(self.min_price))
            except InvalidOperation:
                pass

        if self.max_price:
            try:
                products = products.filter(price__lte=Decimal(self.max_price))
            except InvalidOperation:
                pass

        return products

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Главная страница"
        context["categories"] = Category.objects.all()
        context["category_select"] = self.category
        context["search"] = self.search
        context["min_price"] = self.min_price
        context["max_price"] = self.max_price
        return context


def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.select_related("category"), slug=slug, available=True
    )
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


@staff_member_required
def statistics(request):
    stats = Product.objects.aggregate(
        total=Count("id"),
        average=Avg("price"),
        cheapest=Min("price"),
        highest=Max("price"),
    )
    expensive_count = Product.objects.filter(price__gt=50000).count()

    DONE = Order.Status.COMPLETED
    sold = OrderItem.objects.filter(order__status=DONE)
    sales = sold.aggregate(
        total=Sum(F("price") * F("quantity"), default=0)
    )

    categories = Category.objects.annotate(
        product_count=Count("product"),
        average_price=Avg("product__price"),
        min_price=Min("product__price"),
        max_price=Max("product__price"),
    ).order_by("-product_count", "name")

    status_labels = dict(Order._meta.get_field("status").choices)
    statuses_qs = (
        Order.objects.values("status")
        .annotate(total=Count("id"))
        .order_by("-total")
    )
    statuses = [
        {
            "status": row["status"],
            "label": status_labels.get(row["status"], row["status"]),
            "total": row["total"],
        }
        for row in statuses_qs
    ]

    popular = (
        sold.values("product_id", "product__name")
        .annotate(total_sold=Sum("quantity"))
        .order_by("-total_sold", "product_id")[:5]
    )

    context = {
        "stats": stats,
        "expensive_count": expensive_count,
        "sales": sales,
        "categories": categories,
        "statuses": statuses,
        "popular": popular,
        "order_count": Order.objects.count(),
        "category_count": Category.objects.count(),
    }
    return render(request, "main/statistics.html", context)
