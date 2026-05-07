from django.shortcuts import get_object_or_404, render
from django.utils.timezone import now

from blog.models import Category, Post


HOW_MANY_POSTS_ON_MAIN = 5


def db_query():
    return (Post.objects.select_related(
        'category', 'location', 'author'
    ).filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=now()
    ))


def index(request):
    """Show home page with five new blogs."""
    context = {'post_list': db_query()[:HOW_MANY_POSTS_ON_MAIN]}
    return render(request, 'blog/index.html', context)


def post_detail(request, post_id):
    """Show iformation of the post/id."""
    context = {'post': get_object_or_404(db_query().filter(pk=post_id))}
    return render(request, 'blog/detail.html', context)


def category_posts(request, category_slug):
    """Show all post with tag 'category_slug'."""
    context = {
        'category': get_object_or_404(
            Category.objects.filter(
                slug__exact=category_slug,
                is_published=True
            )
        ),
        'post_list': db_query().filter(
            category__slug__exact=category_slug
        )
    }
    return render(request, 'blog/category.html', context)


# ""Публикации в категории «{{ category.title }}» выводила не тайтл категории,
# а тайтл поста.""

# Именно по этой причине я и меняла на {{ category.category.title }}
# в category.html (до первого ревью)

# Спасибо, за подробные комментарии ◟ʕ´∀`ʔ◞
