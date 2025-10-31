from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import UpdateView, ListView, DetailView, CreateView, DeleteView
from django.urls import reverse
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import *
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# from django.contrib.auth.models import User, Group, Permission
from django.urls import reverse_lazy
from django.db.models import Sum
from django.core.paginator import Paginator
from .forms import *
# from members.models import Manager

# Create your views here.





class HomeView(ListView):
    model = Post
    template_name = 'home.html'
    ordering = ['-id']
    # success_message = "You have successfully logged in."
    paginate_by = 10  # Set the number of items per page

    def get_context_data(self, *args, **kwargs):
        category = Category.objects.all()

        context = super(HomeView, self).get_context_data(*args, **kwargs)
        context['category'] = category

        # Fetch popular posts based on the number of reads (or views)
        popular_posts = Post.objects.order_by('-num_reads')[:6]
        context['popular_posts'] = popular_posts

        # Move pagination-related code outside the get_context_data method
        posts = context['object_list']
        paginator = Paginator(posts, self.paginate_by)
        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        context['page_obj'] = page_obj

        # Include tags in the context
        tags = Post.objects.values_list('tag', flat=True).distinct()
        context['tags'] = tags

        return context


# def load_more(request):
 
#     total_item = int(request.GET.get('total_item'))

#     limit = 3
#     post = list(Post.objects.all()[total_item:total_item+limit])

#     data = {
#         'posts': post
#     }

#     return JsonResponse(data=data)
    

# def demo_posts(request):
 
#     demo_posts = Post.objects.all()[:4]

#     context = {
#         'demo_posts': demo_posts,
#     }

#     return render(request, 'your_template_name.html', context)



class TagView(ListView):
    model = Post
    template_name = 'tag.html'

    def get_queryset(self):
        return Post.objects.all()  # Fetch all posts

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Extract all unique tags from the queryset
        all_tags = set(tag for post in context['object_list'] for tag in post.tag.split(','))
        
        context['all_tags'] = all_tags
        return context
    


class TagPostsView(ListView):
    model = Post
    template_name = 'tag_posts.html'
    context_object_name = 'tag_posts'

    def get_queryset(self):
        tag_name = self.kwargs['tag']
        return Post.objects.filter(tag__icontains=tag_name)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tag_name'] = self.kwargs['tag']
        return context



def Contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        txt = request.POST.get('msg')

        if not name or not email or not subject or not txt:
            messages.error(request, 'All Fields Required')
            return render(request, "contact.html")

        # Use the create method to create and save the form in one step
        ContactForm.objects.create(name=name, email=email, subject=subject, txt=txt)

        messages.success(request, 'Your Message Received')
        return redirect('contact')
    
    return render(request, "contact.html")




@login_required
def Contact_show(request):
    messages = ContactForm.objects.all()
    return render(request, "dashboard/contact_list.html", {'messages': messages})



@login_required
def contact_del(request, pk):
    contact = ContactForm.objects.get(pk=pk)
    contact.delete()
    return redirect('contact_list')




def About(request):

    return render(request, 'about.html')




@login_required
def CategoryView(request, cats):
    category_name = cats.replace('-', ' ')
    category_posts = Post.objects.filter(category__name=category_name)
    return render(request, 'category.html', {'cats': category_name.title(), 'category_posts': category_posts})




@login_required
def CategoryList(request):
    category = Category.objects.all()
    return render(request, 'dashboard/category-list.html',{"category":category})


@login_required
def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.delete()
    return redirect('category-list')


# def Like(request, pk):
#     post = get_object_or_404(Post, id=pk)  

#     if request.method == 'POST' and 'post_id' in request.POST:
#         liked = False

#         if post.likes.filter(id=request.user.id).exists():
#             post.likes.remove(request.user)
#         else:
#             post.likes.add(request.user)
#             liked = True

#     return HttpResponseRedirect(reverse('post_detail', args=[str(pk)]))


class BusinessCategoryView(ListView):
    model = Post
    template_name = 'business.html'
    context_object_name = 'category_posts'
    paginate_by = 10  # Set the number of posts per page

    def get_queryset(self):
        return Post.objects.filter(category__name='Business')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)  # Define 'context' here

        popular_posts = Post.objects.order_by('-num_reads')[:6]
        context['popular_posts'] = popular_posts

        context['category'] = Category.objects.all()

        
         # Move pagination-related code outside the get_context_data method
        posts = context['object_list']
        paginator = Paginator(posts, self.paginate_by)
        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        context['page_obj'] = page_obj  # Add the paginated page object to the context

        tags = [post.tag.split(', ') for post in context['category_posts'] if post.tag]
        context['tags'] = tags
        return context



class CelebritiesView(ListView):
    model = Post
    template_name = 'celebrities.html'
    context_object_name = 'category_posts'
    paginate_by = 10  # Set the number of posts per page

    def get_queryset(self):
        return Post.objects.filter(category__name='Celebrities')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)  # Define 'context' here

        popular_posts = Post.objects.order_by('-num_reads')[:6]
        context['popular_posts'] = popular_posts

         # Move pagination-related code outside the get_context_data method
        posts = context['object_list']
        paginator = Paginator(posts, self.paginate_by)
        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        context['page_obj'] = page_obj  # Add the paginated page object to the context

        tags = [post.tag.split(', ') for post in context['category_posts'] if post.tag]
        context['tags'] = tags
        return context

    


class FashionCategoryView(ListView):
    model = Post
    template_name = 'fashion.html'
    context_object_name = 'category_posts'
    paginate_by = 10  # Set the number of posts per page

    def get_queryset(self):
        return Post.objects.filter(category__name='Fashion')

    def get_context_data(self, **kwargs):
        
        context = super().get_context_data(**kwargs)

         # Move pagination-related code outside the get_context_data method
        posts = context['object_list']
        paginator = Paginator(posts, self.paginate_by)
        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        context['page_obj'] = page_obj  # Add the paginated page object to the context

        tags = [post.tag.split(', ') for post in context['category_posts'] if post.tag]
        context['tags'] = tags
        return context



class MoviesCategoryView(ListView):
    model = Post
    template_name = 'movies.html'
    context_object_name = 'category_posts'
    paginate_by = 10  # Set the number of posts per page

    def get_queryset(self):
        return Post.objects.filter(category__name='Movies')
    
    def get_context_data(self, **kwargs):
      
        context = super().get_context_data(**kwargs)

         # Move pagination-related code outside the get_context_data method
        posts = context['object_list']
        paginator = Paginator(posts, self.paginate_by)
        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        context['page_obj'] = page_obj  # Add the paginated page object to the context

        tags = [post.tag.split(', ') for post in context['category_posts'] if post.tag]
        context['tags'] = tags
        return context
    


class MusicCategoryView(ListView):
    model = Post
    template_name = 'music.html'
    context_object_name = 'category_posts'
    paginate_by = 10  # Set the number of posts per page

    def get_queryset(self):
        return Post.objects.filter(category__name='Music')
    
    def get_context_data(self, **kwargs):
       
        context = super().get_context_data(**kwargs)
         # Move pagination-related code outside the get_context_data method
        posts = context['object_list']
        paginator = Paginator(posts, self.paginate_by)
        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        context['page_obj'] = page_obj  # Add the paginated page object to the context

        tags = [post.tag.split(', ') for post in context['category_posts'] if post.tag]
        context['tags'] = tags
        return context



class SportsCategoryView(ListView):
    model = Post
    template_name = 'sports.html'
    context_object_name = 'category_posts'
    paginate_by = 10  # Set the number of posts per page

    def get_queryset(self):
        return Post.objects.filter(category__name='Sports')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)  # Define 'context' here

        popular_posts = Post.objects.order_by('-num_reads')[:6]
        context['popular_posts'] = popular_posts

        context['category'] = Category.objects.all()

        
         # Move pagination-related code outside the get_context_data method
        posts = context['object_list']
        paginator = Paginator(posts, self.paginate_by)
        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        context['page_obj'] = page_obj  # Add the paginated page object to the context

        tags = [post.tag.split(', ') for post in context['category_posts'] if post.tag]
        context['tags'] = tags
        return context





class PoliticsCategoryView(ListView):
    model = Post
    template_name = 'politics.html'
    context_object_name = 'category_posts'
    paginate_by = 10  # Set the number of posts per page

    def get_queryset(self):
        return Post.objects.filter(category__name='Politics')

    def get_context_data(self, **kwargs):
  
        context = super().get_context_data(**kwargs)
         # Move pagination-related code outside the get_context_data method
        posts = context['object_list']
        paginator = Paginator(posts, self.paginate_by)
        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        context['page_obj'] = page_obj  # Add the paginated page object to the context
        tags = [post.tag.split(', ') for post in context['category_posts'] if post.tag]
        context['tags'] = tags
        return context


# @login_required
class Post_Detail(DetailView):
    model = Post
    template_name = 'post_detail.html'

    def get_context_data(self, *args, **kwargs):
        context = super().get_context_data(*args, **kwargs)

        # Retrieve the post object from the view
        popular_posts = Post.objects.order_by('-num_reads')[:3]
        context['popular_posts'] = popular_posts

        post = self.object

        # Increment the number of reads/views for this post
        post.num_reads += 1
        post.save()

        # Get total likes for the post
        # total_likes = post.total_likes()

        # Check if the current user has liked the post
        # liked = False
        # if self.request.user.is_authenticated:
        #     if post.likes.filter(id=self.request.user.id).exists():
        #         liked = True

        # Get tags for the post
        tags = post.tag.split(', ') if post.tag else []  # Assuming tags are separated by ', '
        context['tags'] = tags

        # Add context data
        context['category'] = Category.objects.all()
        # context['total_likes'] = total_likes
        # context['liked'] = liked
        return context
    


class AddPostView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'dashboard/add_blog.html'
    success_url = reverse_lazy('add_blog')


    def form_valid(self, form):
        # Set the author of the post as the currently logged-in user
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = Category.objects.all()
        return context



class UpdatePostView(UpdateView):
    model = Post
    form_class  = EditForm
    template_name = 'dashboard/edit_blog_post.html'
    # fields = ['title', 'slug', 'text', 'image']


# class DeletePostView(DeleteView):
#     model = Post
#     template_name = 'dashboard/delete_post.html'
#     success_url = reverse_lazy('post_list')
 


@login_required
def DeletePost(request, pk):
    post = get_object_or_404(Post, pk=pk)
    post.delete()
    return redirect('post_list')



class AddCategoryView(CreateView):
    model = Category
    template_name = 'dashboard/add_category.html'
    fields = '__all__'
    success_url = reverse_lazy('add_category')




@login_required
def panel(request):

    # login check start
    if not request.user.is_authenticated:
        return redirect('login')
    # login check end
    
    post_count = Post.objects.filter(author=request.user).count()
    num_reads = Post.objects.filter(author=request.user).aggregate(Sum('num_reads'))['num_reads__sum'] or 0

    category_count = Category.objects.count()
    msg = ContactForm.objects.all()
    user_count = User.objects.count()
    return render(request, 'dashboard/index.html', {'post_count': post_count, 'num_reads': num_reads, 'category_count': category_count, 'msg':msg ,'user_count': user_count})


@login_required
def post_list(request):
    posts = Post.objects.all()
    return render(request, 'dashboard/post_list.html', {'posts': posts})





@login_required
def user_list(request):
    users = User.objects.all()
    return render(request, 'dashboard/user_list.html', {'users': users})


@login_required
def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.delete()
    return redirect('user_list')