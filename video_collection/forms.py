from django import forms
from .models import Video

# creating a form new video
class VideoForm(forms.ModelForm):
    class Meta:
        # it will link to the Video model
        model = Video
        fields = ['name', 'url', 'notes']


class SearchForm(forms.Form):
    # it will labeled the appear of the form and maximum length for the search term
    search_term = forms.CharField(label='Search Videos', max_length=200)