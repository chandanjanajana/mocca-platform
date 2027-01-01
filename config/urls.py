from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from portal import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("membership/", views.membership, name="membership"),
    path("membership/request/<int:plan_id>/", views.request_membership, name="request_membership"),
    path("seller/apply/", views.seller_apply, name="seller_apply"),
    path("module/<slug:slug>/", views.module_page, name="module_page"),
    path("product/<slug:slug>/", views.product_detail, name="product_detail"),
    path("course/<slug:slug>/", views.course_detail, name="course_detail"),
    path("service/<slug:slug>/", views.service_detail, name="service_detail"),
    path("job/<slug:slug>/", views.job_detail, name="job_detail"),
    path("forum/", views.forum, name="forum"),
    path("forum/new/", views.create_forum_post, name="create_forum_post"),
    path("booking/request/<int:service_id>/", views.booking_request, name="booking_request"),
    path("utilities/<slug:slug>/", views.utility_detail, name="utility_detail"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
