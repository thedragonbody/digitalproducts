from django.db import models

# Create your models here.
class Category(models.Model):
    parent = models.ForeignKey(
        "self",
        verbose_name="parent", 
        blank=True, 
        null=True, 
        on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    description = models.TextField(max_length=3500, blank=True)
    is_enable = models.BooleanField(default=True)
    avatar = models.ImageField(blank=True, upload_to="categories/")
    created_time = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = "categories"
        verbose_name = "Category"
        verbose_name_plural = "Categories"
    
    def __str__(self):
        return self.title
class Product(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField(max_length=3500, blank=True)
    avatar = models.ImageField(blank=True, upload_to="products/")
    is_enable = models.BooleanField(default=True)
    created_time = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)
    categories = models.ManyToManyField("Category", verbose_name="categories", blank=True)

    class Meta:
        db_table = "products"
        verbose_name = "Category"
        verbose_name_plural = "Categories"

    def __str__(self):
        return (f"{self.title}, {self.pk}")
    
class File(models.Model):
    product = models.ForeignKey("product", verbose_name="product", on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    file = models.FileField(upload_to="files/%Y/%m/%d/")
    is_enable = models.BooleanField(default=True)
    created_time = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "files"
        verbose_name = "File"
        verbose_name_plural = "Files"

    def __str__(self):
        return (f"{self.title},{self.pk}")
    
