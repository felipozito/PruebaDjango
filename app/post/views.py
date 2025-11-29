from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth import login,authenticate,logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Post,Comment,Like
from .forms import PostForm,CommentForm

# POST
def home(request):
    posts =  Post.objects.all()
    return render(request, 'blog/home.html', {'posts' : posts})
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.all()
    user_liked = False
    if request.user.is_authenticated:
        user_liked = Like.objects.filter(post=post, user=request.user).exists()
    
    if request.method == 'POST' and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            messages.success(request, 'Comentario agregado exitosamente!')
            return redirect('post_detail', pk=post.pk)
    else:
        form = CommentForm()
    
    return render(request, 'blog/post_detail.html', {
        'post': post,
        'comments': comments,
        'form': form,
        'user_liked': user_liked
    })

@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit= False)
            post.author = request.user
            post.save()
            messages.success(request, 'POST CREADO')
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()
    
    return render(request,'blog/post_form.html',{
        'form':form,
        'title':'Crear Post'
    })

@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk, author = request.user)
    
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request,"Editado")
            return redirect('post_detail', pk = post.pk)
    else:
        form = PostForm(instance=post)
        
    return render(request,'blog/post_form.html',{
        'form':form,
        'title':'Post Editar'
    })
    
@login_required
def post_delete(request,pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    
    if request.method == "POST":
        post.delete()
        messages.success(request, "Borrado")
        return redirect('home')
    
    return render(request, 'blog/post_confirm_delete.html',{'post':post})

# COMMENTS
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            messages.success(request,"Comentario Agregado")
    return redirect('post_detail', pk=post.pk)
        
# LIKES
def like_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    # Verificar si el usuario ya dio like
    like_exists = Like.objects.filter(post=post, user=request.user).exists()
    if like_exists:
        # Si ya existía, eliminar el like
        Like.objects.filter(post=post, user=request.user).delete()
        messages.success(request, 'Like removido')
    else:
        # Si no existía, crear el like
        Like.objects.create(post=post, user=request.user)
        messages.info(request, 'Like agregado')
    
    return redirect('post_detail', pk=post.pk)
    
# PERFIL
def my_post(request):
    posts=Post.objects.filter(author = request.user)
    return render(request, 'blog/my_post.html',{'posts':posts})
    
def custom_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username = username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request,"Bienvenido")
                return redirect('home')
    else:
        form = AuthenticationForm()
        
    return render(request, 'blog/login.html',{'form':form})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request,"Registro Generado")
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'blog/register.html', {'form': form}) 
         
def custom_logout(request):
    logout(request)
    messages.success(request,"Cerrado Sesion")
    return redirect('home')
    