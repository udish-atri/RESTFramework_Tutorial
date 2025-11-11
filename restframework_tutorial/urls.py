from django.urls import path, include

urlpatterns = [
    path("", include("restframework_tutorial.snippets.urls")),
]

# Add login URLs for the browsable API
urlpatterns += [
    path("api-auth/", include("rest_framework.urls")),
]
