from django.urls import path
from test_app.views import home ,edit ,delete # This imports views from your app

urlpatterns = [
    path('', home, name='home'),  
    path('edit/<int:id>/',edit, name='edit'),  
    path('delete/<int:id>/', delete, name='delete'),  
    # Root URL will point to user1_home view
]
