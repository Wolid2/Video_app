from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.db.models.functions import Lower
from .forms import VideoForm, SearchForm
from .models import Video


# Create your views here.



# creating home view
def home(request):
    app_name = 'Exercise Video'
    return render(request, 'video_collection/home.html', {'app_name': app_name})

# creating add video view
def add(request):
    # it will check if the form is submitted
    if request.method == 'POST':
        form = VideoForm(request.POST)
        # check whether it's valid:
        if form.is_valid():
            try:
              #  save the new video to the database
               form.save()
               return redirect('video_list')
              #  messages.info(request, 'New video added successfully!')
              #  form = VideoForm()
              # it will catch the errior if there is something wrong
            except ValidationError  :
                messages.warning(request, 'Invalid Youtube URL')
            except IntegrityError:
                messages.warning(request, 'You already added that video')    


# if the form is not valid it will print warning messages
        messages.warning(request, 'Please check the data entered and try again.')
        return render(request, 'video_collection/add.html', {'new_video_form': form})
        

  
    form = VideoForm()
    return render (request, 'video_collection/add.html', {'new_video_form': form})

# creating video list view
def video_list(request):
    # it will create a search form
    search_form = SearchForm(request.GET)
# if the  search form has corrrect input
    if search_form.is_valid():
        # it will get the search term entered
        search_term = search_form.cleaned_data['search_term']
        # it will get the video that match the search term
        videos = Video.objects.filter(name__icontains=search_term).order_by(Lower('name'))
        return render(request, 'video_collection/video_list.html', {'videos': videos, 'search_form': search_form})
    else:
        # if the search form is not valid it will show all the videos
        search_form = SearchForm()
        videos = Video.objects.all().order_by(Lower('name'))



    videos = Video.objects.all()
    return render(request, 'video_collection/video_list.html', {'videos': videos, 'search_form': search_form})
    

