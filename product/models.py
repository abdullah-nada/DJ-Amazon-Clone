from django.db import models
from taggit.managers import TaggableManager
from django.contrib.auth.models import User
from django.utils import timezone
from django.utils.text import slugify
from django.utils.translation import gettext as _

# Create your models here.

Flage_type=(
    ('new','new'),
    ('sale','sale'),
    ('feature','feature')
    )

class Product(models.Model):
    name = models.CharField(_("name"),max_length=100)
    flag=models.CharField(_('flag'),max_length=20,choices=Flage_type)
    price=models.FloatField(_('price'))
    image=models.ImageField(_('image'),upload_to='product')
    skue=models.IntegerField(_('skue'))
    subtitle=models.TextField(_('subtitle'),max_length=200)
    description=models.TextField(_('description'),max_length=200)
    brand=models.ForeignKey('Brand',verbose_name='brand',related_name='product_brand',on_delete=models.SET_NULL,null=True)
    tags=TaggableManager()

    slug=models.SlugField(blank=True,null=True)

    def save(self, *args, **kwargs):
        self.slug=slugify(self.name)
        super(Product,self).save(*args,**kwargs)

    def __str__(self):
        return self.name


class ProductImage(models.Model):
    poduct=models.ForeignKey(Product,verbose_name='product',related_name='ProductImage',on_delete=models.CASCADE)
    image=models.ImageField(_('image'),upload_to='product_image')



class Brand(models.Model):
    name=models.CharField(_('name'),max_length=100)
    image=models.ImageField(_('image'),upload_to='brand')

    slug=models.SlugField(blank=True,null=True)
    def save(self, *args, **kwargs):
        self.slug=slugify(self.name)
        super(Brand,self).save(*args,**kwargs)


    def __str__(self):
        return self.name



class Review(models.Model):
    user=models.ForeignKey(User,verbose_name='user',related_name='Review_user',on_delete=models.SET_NULL,null=True)
    product=models.ForeignKey(Product,verbose_name='product',related_name='review_pro',on_delete=models.CASCADE)
    review=models.TextField(_('review'),max_length=300)
    rate=models.IntegerField(_('rate'),choices=[(i,i) for i in range(1,6)])
    created_at=models.DateTimeField(default=timezone.now)


    def __str__(self):
        return f'{self.user} - {self.product} - {self.rate}'

 
