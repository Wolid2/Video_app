from django.db import models
from django.core.exceptions import ValidationError
from urllib import parse

# Create your models here.
# creating Video model
class Video(models.Model):
    name = models.CharField(max_length=200)
    url = models.URLField(max_length=400)
    notes = models.TextField(blank=True, null=True)
    video_id = models.CharField(max_length=40, unique=True)



# Override the save method to extract video ID from URL
    def save(self, *args, **kwargs):
        try: 
            # check if the URL is a valid Youtube URL  
            if not self.url.startswith('https://www.youtube.com/watch'):
                raise ValidationError(f'Not a  Youtube URL {self.url}')
            # parse the URL to get the video ID
            url_components = parse.urlparse(self.url)
            query_string = url_components.query

            # check if the query string is present
            if not query_string:
                raise ValidationError(f'Invalid Youtube URL {self.url}')
            # Parse query into a dictionary
            parameters = parse.parse_qs(query_string, strict_parsing=True)
            v_parameters_list = parameters.get('v')

            # if not found raise validation error
            if not v_parameters_list:
                raise ValidationError(f'Invalid Youtube URL, missing parameters {self.url}')
            
            # it will store the video id
            self.video_id = v_parameters_list[0]
            
        except Exception as e:
            raise ValidationError(f'Unable to Parse URL {self.url}') from e
        
        super().save(*args, **kwargs)

    def __str__(self):
        return f'ID: {self.pk} - Name: {self.name}, URL: {self.url}, Video ID: {self.video_id}, Notes: {self.notes[:200]}'
    
    
