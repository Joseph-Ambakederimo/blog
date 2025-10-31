from django.urls import path
from .views import  *



urlpatterns = [
   
    path("panal/manager/list/", manager_list, name="manager_list"),
    # path("panal/manager/group/", manager_group, name="manager_group"),
    # path("panal/manager/group/show/<int:pk>/", users_groups, name="users_groups"),
    # path("panal/manager/addtogroup/<int:pk>/", add_users_groups, name="add_users_groups"),
    # path("panal/manager/deltogroup/<int:pk>/<str:name>/", del_users_groups, name="del_users_groups"),


    # path("panal/manager/group/add", add_manager_group, name="add_manager_group"),
    path("panal/manager/del/<int:pk>/", manager_del, name="manager_del"),
    # path("panel/manager/group/del/<str:name>/", del_manager_group, name="del_manager_group"),
    path('panel/answer_contact/<int:contact_id>/', answer_contact, name='answer_contact'),
      
]