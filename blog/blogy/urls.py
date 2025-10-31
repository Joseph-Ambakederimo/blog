from django.urls import path
from .views import  *



urlpatterns = [
   
    path("", HomeView.as_view(), name="home"),
    path('contact/', Contact, name='contact'),
    # path('news/', News, name='news'),
    path('about/', About, name='about'),
    # path('load/', load_more, name='load'),

    path('tags/', TagView.as_view(), name='all_tags'),
    path('tags/<str:tag>/', TagPostsView.as_view(), name='tag_posts'),  # Create a new view for displaying posts by tag
    path('panel/', panel, name='panel'),
    path('panel/post_list/', post_list, name='post_list'),
    path('panel/contact_list/', Contact_show, name='contact_list'),
    path('panel/contact_list/del/<int:pk>/', contact_del, name='contact_del'),


    path('panel/user_list/', user_list, name='user_list'),
    path('panel/delete_user/<int:user_id>/', delete_user, name='delete_user'),

    path("panel/add_category/", AddCategoryView.as_view(), name="add_category"),
    path('panel/category_list/delete/<int:pk>/', delete_category, name='delete_category'),
    path("panel/category-list/", CategoryList, name="category-list"),
    path('celebrities/', CelebritiesView.as_view(), name='celebrities'),
    path('sports/', SportsCategoryView.as_view(), name='sports_category'),
    path('politics/', PoliticsCategoryView.as_view(), name='politics_category'),
    # path('delete_post/<int:pk>/', DeletePost, name='delete_post'),
    path('business/', BusinessCategoryView.as_view(), name='business_category'),
    # path('demo-posts/', demo_posts, name='demo_posts'),
  
    path('post/<int:pk>/', Post_Detail.as_view(), name='post_detail'),
    path('add_blog/', AddPostView.as_view(), name='add_blog'),
    path("post/edit/<int:pk>/", UpdatePostView.as_view(), name="edit_blog_post"),
    path("post/<int:pk>/delete", DeletePost, name="delete_post"),
    path("category/<str:cats>/", CategoryView, name="category"),

    path('fashion/', FashionCategoryView.as_view(), name='fashion_category'),
    path('movies/', MoviesCategoryView.as_view(), name='movies_category'),
    path('music/', MusicCategoryView.as_view(), name='music_category'),

    # path("like/<int:pk>/", Like, name="like_post"),
]