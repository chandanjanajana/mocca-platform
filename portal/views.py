from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .forms import RegisterForm, VendorApplyForm, ForumPostForm, BookingForm
from .models import (MembershipPlan, Subscription, VendorProfile, Product, Course,
                     Service, ForumPost, Job, UtilityTool, Booking, Enrollment)

MODULES = {
    "education": ("MOCCA Education", "Courses, learning resources and educational materials."),
    "store": ("MOCCA Store", "Physical products from MOCCA and approved sellers."),
    "digital": ("MOCCA Digital", "Downloadable books, notes, templates and digital resources."),
    "services": ("MOCCA Services", "Professional and technical services."),
    "community": ("MOCCA Community", "Share ideas, ask questions and learn together."),
    "careers": ("MOCCA Careers", "Jobs, internships and career opportunities."),
    "booking": ("MOCCA Booking", "Appointments, workshops and event bookings."),
    "utilities": ("MOCCA Utilities", "Useful online tools and calculators."),
}

def active_membership(user):
    if not user.is_authenticated:
        return None
    return user.subscriptions.filter(status="active", expires_at__gt=timezone.now()).select_related("plan").order_by("-expires_at").first()

def home(request):
    context = {
        "modules": MODULES,
        "products": Product.objects.filter(status="published")[:6],
        "courses": Course.objects.filter(status="published")[:4],
        "services": Service.objects.filter(status="published")[:4],
        "jobs": Job.objects.filter(status="published")[:4],
    }
    return render(request, "home.html", context)

def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Account created. Select a membership plan to activate your member access.")
        return redirect("membership")
    return render(request, "registration/register.html", {"form": form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect("dashboard")
    return render(request, "registration/login.html", {"form": form})

@login_required
def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect("home")
    return redirect("dashboard")

@login_required
def dashboard(request):
    subscription = active_membership(request.user)
    return render(request, "dashboard.html", {
        "subscription": subscription,
        "pending_subscriptions": request.user.subscriptions.filter(status="pending"),
        "orders_note": "Online checkout will be added with the payment gateway integration.",
        "my_products": request.user.products.all()[:5],
        "my_courses": request.user.courses.all()[:5],
    })

def membership(request):
    plans = MembershipPlan.objects.filter(active=True)
    current = active_membership(request.user) if request.user.is_authenticated else None
    return render(request, "membership.html", {"plans": plans, "current": current})

@login_required
def request_membership(request, plan_id):
    if request.method != "POST":
        return redirect("membership")
    plan = get_object_or_404(MembershipPlan, pk=plan_id, active=True)
    Subscription.objects.create(user=request.user, plan=plan, status="pending")
    messages.info(request, "Membership request recorded. An administrator must verify payment and activate it. Payment gateway integration is not enabled yet.")
    return redirect("dashboard")

@login_required
@login_required
def seller_apply(request):
    if hasattr(request.user, "vendor_profile"):
        messages.info(request, "You already have a seller application.")
        return redirect("dashboard")
    form = VendorApplyForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        profile = form.save(commit=False)
        profile.user = request.user
        profile.save()
        messages.success(request, "Seller application submitted for administrator approval.")
        return redirect("dashboard")
    return render(request, "form_page.html", {"form": form, "heading": "Become a MOCCA Seller"})

def module_page(request, slug):
    if slug not in MODULES:
        return render(request, "404.html", status=404)
    title, description = MODULES[slug]
    data = {}
    if slug in ("store", "digital"):
        kind = "physical" if slug == "store" else "digital"
        data["products"] = Product.objects.filter(status="published", kind=kind)
    elif slug == "education":
        data["courses"] = Course.objects.filter(status="published")
    elif slug == "services":
        data["services"] = Service.objects.filter(status="published")
    elif slug == "community":
        data["posts"] = ForumPost.objects.filter(approved=True)
    elif slug == "careers":
        data["jobs"] = Job.objects.filter(status="published")
    elif slug == "utilities":
        data["tools"] = UtilityTool.objects.filter(active=True)
    return render(request, "module.html", {"title": title, "description": description, "slug": slug, **data})

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, status="published")
    return render(request, "detail.html", {"item": product, "kind": "product"})

def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug, status="published")
    return render(request, "detail.html", {"item": course, "kind": "course"})

@login_required
def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug, status="published")
    return render(request, "detail.html", {"item": service, "kind": "service"})

@login_required
def booking_request(request, service_id):
    service = get_object_or_404(Service, pk=service_id, status="published")
    form = BookingForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        booking = form.save(commit=False)
        booking.user = request.user
        booking.service = service
        booking.save()
        messages.success(request, "Booking request submitted.")
        return redirect("dashboard")
    return render(request, "form_page.html", {"form": form, "heading": f"Book: {service.title}"})

def forum(request):
    posts = ForumPost.objects.filter(approved=True)
    return render(request, "forum.html", {"posts": posts})

@login_required
def create_forum_post(request):
    form = ForumPostForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.save()
        messages.success(request, "Your discussion has been submitted.")
        return redirect("forum")
    return render(request, "form_page.html", {"form": form, "heading": "Create a discussion"})

def job_detail(request, slug):
    job = get_object_or_404(Job, slug=slug, status="published")
    return render(request, "detail.html", {"item": job, "kind": "job"})

def utility_detail(request, slug):
    tool = get_object_or_404(UtilityTool, slug=slug, active=True)
    return render(request, "detail.html", {"item": tool, "kind": "utility"})
