from django.urls import path
from .views import SiteProfileView, ProjectList, ContactSubmit

urlpatterns = [
    path("profile/", SiteProfileView.as_view(), name="profile"),
    path("projects/", ProjectList.as_view(), name="projects"),
    path("contact/", ContactSubmit.as_view(), name="contact"),
]
