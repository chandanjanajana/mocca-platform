from django.contrib import admin
from .models import (MembershipPlan, Subscription, VendorProfile, Category, Product,
                     Course, Lesson, Enrollment, Service, Booking, ForumPost,
                     Job, JobApplication, UtilityTool)

admin.site.site_header = "MOCCA Administration"
admin.site.site_title = "MOCCA Admin"
admin.site.index_title = "Platform management"

@admin.register(MembershipPlan)
class MembershipPlanAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "duration_days", "active")
    list_filter = ("active",)
    search_fields = ("name",)

@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ("user", "plan", "status", "requested_at", "expires_at")
    list_filter = ("status", "plan")
    search_fields = ("user__username", "user__email")
    actions = ["activate_selected"]

    @admin.action(description="Activate selected subscriptions (manual payment verification)")
    def activate_selected(self, request, queryset):
        for subscription in queryset:
            subscription.activate()

@admin.register(VendorProfile)
class VendorProfileAdmin(admin.ModelAdmin):
    list_display = ("business_name", "user", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("business_name", "user__username")

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("title", "vendor", "kind", "price", "stock", "status", "created_at")
    list_filter = ("kind", "status")
    search_fields = ("title", "description", "vendor__username")
    prepopulated_fields = {"slug": ("title",)}

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "instructor", "price", "status")
    list_filter = ("status",)
    search_fields = ("title", "instructor__username")
    prepopulated_fields = {"slug": ("title",)}

class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "order")

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("user", "course", "enrolled_at")

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "provider", "price", "status")
    list_filter = ("status",)
    prepopulated_fields = {"slug": ("title",)}

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("service", "user", "preferred_date", "status")
    list_filter = ("status",)

@admin.register(ForumPost)
class ForumPostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "approved", "created_at")
    list_filter = ("approved",)
    search_fields = ("title", "body")

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title", "organisation", "location", "status", "created_at")
    list_filter = ("status",)
    prepopulated_fields = {"slug": ("title",)}

@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ("job", "applicant", "created_at")

@admin.register(UtilityTool)
class UtilityToolAdmin(admin.ModelAdmin):
    list_display = ("title", "active")
    list_filter = ("active",)
    prepopulated_fields = {"slug": ("title",)}

admin.site.register(Category)
