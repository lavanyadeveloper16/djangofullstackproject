from django.db import models

class Product(models.Model):
    product_name=models.CharField(max_length=200,null=True)
    product_code=models.CharField(max_length=200,null=True)
    price=models.FloatField(max_length=200)
    gst=models.CharField(max_length=200)
    
    food_product = models.BooleanField(default=False)

    def __str__(self):
        return self.product_name
