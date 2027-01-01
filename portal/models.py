from django.conf import settings
from django.db import models
from django.utils.text import slugify
from django.utils import timezone

class MembershipPlan(models.Model):
    name = models.CharField(max_length=80)
    price = models.DecimalField(max_digits=9, decimal_places=2)
    duration_days = models.PositiveIntegerField(default=365)
    description = models.TextField(blank=True)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["price"]

    def __str__(self):
        return f"{self.name} (₹{self.price})"

class Subscription(models.Model):
    STATUS = [("pending", "Pending payment"), ("active", "Active"), ("expired", "Expired"), ("cancelled", "Cancelled")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="subscriptions")
    plan = models.ForeignKey(MembershipPlan, on_delete=models.PROTECT)
    status = models.CharField(max_length=12, choices=STATUS, default="pending")
    requested_at = models.DateTimeField(auto_now_add=True)
    starts_at = models.DateTimeField(null=True, blank=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    admin_note = models.CharField(max_length=255, blank=True)

    def activate(self):
        now = timezone.now()
        self.status = "active"
        self.starts_at = now
        self.expires_at = now + timezone.timedelta(days=self.plan.duration_days)
        self.save()

    @property
    def is_current(self):
        return self.status == "active" and self.expires_at and self.expires_at > timezone.now()

    def __str__(self):
        return f"{self.user} - {self.plan} ({self.status})"

class VendorProfile(models.Model):
    STATUS = [("pending", "Pending review"), ("approved", "Approved"), ("rejected", "Rejected"), ("suspended", "Suspended")]
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="vendor_profile")
    business_name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    status = models.CharField(max_length=12, choices=STATUS, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.business_name

class Category(models.Model):
    MODULES = [("store", "Store"), ("digital", "Digital"), ("education", "Education"), ("services", "Services")]
    name = models.CharField(max_length=100)
    module = models.CharField(max_length=20, choices=MODULES)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.module})"

class Product(models.Model):
    KIND = [("physical", "Physical"), ("digital", "Digital")]
    STATUS = [("draft", "Draft"), ("pending", "Pending approval"), ("published", "Published"), ("rejected", "Rejected")]
    vendor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="products")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=180)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    kind = models.CharField(max_length=10, choices=KIND, default="physical")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    digital_file = models.FileField(upload_to="digital_products/", blank=True, null=True)
    status = models.CharField(max_length=12, choices=STATUS, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class Course(models.Model):
    STATUS = [("draft", "Draft"), ("published", "Published")]
    instructor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="courses")
    title = models.CharField(max_length=180)
    slug = models.SlugField(unique=True, blank=True)
    summary = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=12, choices=STATUS, default="draft")
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=180)
    content = models.TextField(blank=True)
    attachment = models.FileField(upload_to="lessons/", blank=True, null=True)
    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.course}: {self.title}"

class Enrollment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "course"], name="unique_course_enrollment")]

class Service(models.Model):
    STATUS = [("pending", "Pending"), ("published", "Published"), ("rejected", "Rejected")]
    provider = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="services")
    title = models.CharField(max_length=180)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=12, choices=STATUS, default="pending")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class Booking(models.Model):
    STATUS = [("requested", "Requested"), ("confirmed", "Confirmed"), ("completed", "Completed"), ("cancelled", "Cancelled")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.PROTECT)
    preferred_date = models.DateField()
    message = models.TextField(blank=True)
    status = models.CharField(max_length=12, choices=STATUS, default="requested")
    created_at = models.DateTimeField(auto_now_add=True)

class ForumPost(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=180)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    approved = models.BooleanField(default=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

class Job(models.Model):
    STATUS = [("draft", "Draft"), ("published", "Published"), ("closed", "Closed")]
    posted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    title = models.CharField(max_length=180)
    slug = models.SlugField(unique=True, blank=True)
    organisation = models.CharField(max_length=180)
    location = models.CharField(max_length=150, blank=True)
    description = models.TextField()
    application_email = models.EmailField(blank=True)
    status = models.CharField(max_length=12, choices=STATUS, default="draft")
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class JobApplication(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    applicant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    cover_note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class UtilityTool(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    instructions = models.TextField(blank=True)
    active = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
