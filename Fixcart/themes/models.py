from django.db import models

# Create Theme models.

class Theme(models.Model):

    banner = models.ImageField(upload_to='media/banners/', max_length=255)
    caption = models.TextField()
 
