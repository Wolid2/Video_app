from django.test import TestCase
from django.urls import reverse
from .models import Video
from django.db import IntegrityError
from django.core.exceptions import ValidationError
# Create your tests here.



class TestHomePage(TestCase):
    def test_app_title_message_shown_on_home_page(self):
        url = reverse('home')
        response = self.client.get(url)
        self.assertContains(response, 'Exercise Video')


class TestAddVideos(TestCase):
    
    def test_add_video(self):
        
        valid_video = {
            'name' : 'Push ups',
            'url' : 'https://www.youtube.com/watch?v=vbJxymW5xj0',
            'notes' : 'A basic push up exercise video'
        }

        url = reverse('add_video')
        response = self.client.post(url, data=valid_video , follow=True)

        self.assertTemplateUsed(response, 'video_collection/video_added.html')

        self.assertContains(response, 'Push ups')
        self.assertContains(response, 'https://www.youtube.com/watch?v=vbJxymW5xj0')
        self.assertContains(response, 'A basic push up exercise video')

        video_count = Video.objects.count()
        self.assertEqual(video_count, 1)

        video = Video.objects.first()
        self.assertEqual(video.name, 'Push ups')
        self.assertEqual(video.url, 'https://www.youtube.com/watch?v=vbJxymW5xj0')
        self.assertEqual(video.notes, 'A basic push up exercise video')
        self.assertEqual(video.video_id, 'vbJxymW5xj0')
    
    def test_add_video_invalid_url_not_added(self):

        invalid_urls = [
            'https://www.youtube.com/watch',
            'https://www.youtube.com/watch?v',
            'https://www.youtube.com/watch?abc'
        ]

        for invalid_url in invalid_urls:
            new_video = {
                'name': 'Invalid Video',
                'url': invalid_url,
                'notes': 'An invalid video'
            }

            url = reverse('add_video')
            response = self.client.post(url, data=new_video, follow=True)

            self.assertTemplateUsed(response, 'video_collection/add_video.html')
            messages = response.context['messages']
            message_text = [message.message for message in messages ]

            self.assertIn('Invalid Youtube URL', messages)
            self.assertIn('Please check the data entered and try again.', message_text)

            video_count = Video.objects.count()
            self.assertEqual(video_count, 0)  






            video_count = Video.objects.count()
            self.assertEqual(video_count, 1)

            video = Video.objects.first()
            self.assertEqual(video.name, 'Push ups')
            self.assertEqual(video.url, 'https://www.youtube.com/watch?v=vbJxymW5xj0')
            self.assertEqual(video.notes, 'A basic push up exercise video')
            self.assertEqual(video.video_id, 'vbJxymW5xj0')



class TestVideoList(TestCase):
    
    def test_all_videos_displayed_in_all_correct_order(self):
        video1 = Video.objects.create(
            name = 'Squats',
            url = 'https://www.youtube.com/watch?v=12345678901',
            notes = 'A basic squat exercise video'
        )

        video2 = Video.objects.create(
            name = 'Push ups',
            url = 'https://www.youtube.com/watch?v=vbJxymW5xj0',
            notes = 'A basic push up exercise video'
        )
        video3 = Video.objects.create(
            name = 'Lunges',
            url = 'https://www.youtube.com/watch?v=abcdefghijk',
            notes = 'A basic lunge exercise video'
        )
        video4 = Video.objects.create(
            name = 'Burpees',
            url = 'https://www.youtube.com/watch?v=09876543210',
            notes = 'A basic burpee exercise video'
        )

        expected_order = [video4, video3, video2, video1]

        url = reverse('video_list')
        response = self.client.get(url)

        videos_in_template = list(response.context['videos'])

        self.assertEqual(videos_in_template, expected_order)

        
    def test_no_video_message(self):
          url = reverse('video_list')
          response = self.client.get(url)
          self.assertContains(response, 'No videos')
          self.assertEqual(len(response.context['videos']), 0)
    def test_video_number_message_one_video(self):
        video3 = Video.objects.create(
            name = 'Lunges',
            url = 'https://www.youtube.com/watch?v=abcdefghijk',
            notes = 'A basic lunge exercise video'
        )

        url = reverse('video_list')
        response = self.client.get(url)
        self.assertContains(response, '1 video')
        self.assertNotContains(response, 'videos')

    def test_video_number_message_two_video(self):
        video3 = Video.objects.create(
            name = 'Dumbell',
            url = 'https://www.youtube.com/watch?v=abcde34ijk',
            notes = 'A basic Dumbell exercise video'
        )

        url = reverse('video_list')
        response = self.client.get(url)
        self.assertContains(response, '1 video')
        self.assertNotContains(response, 'videos')

        url = reverse('video_list')
        response = self.client.get(url)
        self.assertContains(response, '1 video')
        self.assertNotContains(response, 'videos')



class TestVideoSearch(TestCase):
    pass
    


class TestVideoModel(TestCase):
    
    def test_duplicate_video_raises_integrity_error(self):
        video1 = Video.objects.create(
            name = 'Push ups',
            url = 'https://www.youtube.com/watch?v=vbJxymW5xj0',
            notes = 'A basic push up exercise video'
        )

        with self.assertRaises(IntegrityError):
            video2 = Video.objects.create(
                name = 'Push ups Duplicate',
                url = 'https://www.youtube.com/watch?v=vbJxymW5xj0',
                notes = 'A duplicate push up exercise video'
            )
        
       