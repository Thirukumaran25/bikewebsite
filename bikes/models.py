from django.db import models

# Create your models here.

class Homecontent1(models.Model):
    title=models.CharField(max_length=100)
    para=models.CharField(max_length=500)
    image=models.ImageField(upload_to='bike')

    def __str__(self):
        return self.title
    
class Homecontent2(models.Model):
    para=models.CharField(max_length=500)
    image=models.ImageField(upload_to='bike')

    def __str__(self):
        return self.para
    

class Homecontent3(models.Model):
    title1=models.CharField(max_length=100)
    para1=models.CharField(max_length=500)
    image1=models.ImageField(upload_to='bike')
    title2=models.CharField(max_length=100)
    para2=models.CharField(max_length=500)
    image2=models.ImageField(upload_to='bike')

    def __str__(self):
        return self.title1


class Homecontent4(models.Model):
    title=models.CharField(max_length=100)
    image=models.ImageField(upload_to='bike')
    para1=models.CharField(max_length=500)
    para2=models.CharField(max_length=500)
    para3=models.CharField(max_length=500)
    para4=models.CharField(max_length=500)

    def __str__(self):
        return self.title
    
class Homecontent5(models.Model):
    title=models.CharField(max_length=100)
    image=models.ImageField(upload_to='bike')
    para=models.CharField(max_length=500)

    def __str__(self):
        return self.title
    

class Homecontent7(models.Model):
    title=models.CharField(max_length=100)
    para=models.CharField(max_length=500)
    image=models.ImageField(upload_to='bike')

    def __str__(self):
        return self.title
    
#sellbike
class Sellcontent1(models.Model):
    para=models.CharField(max_length=500)
    image1=models.ImageField(upload_to='bike')
    image2=models.ImageField(upload_to='bike')

    def __str__(self):
        return self.para
    
class Sellcontent2(models.Model):
    image=models.ImageField(upload_to='bike')

    def __str__(self):
        return "Sell Section 2 Image"
    
class Sellcontent3(models.Model):
    title=models.CharField(max_length=100)
    image=models.ImageField(upload_to='bike')

    def __str__(self):
        return self.title

 #login and register page   

class Aboutcontent1(models.Model):
    image=models.ImageField(upload_to='bike')

class Logincontent1(models.Model):
    image=models.ImageField(upload_to='bike')


#about page

class Aboutcontent(models.Model):
    title=models.CharField(max_length=100)
    para=models.CharField(max_length=500)
    image=models.ImageField(upload_to='bike')

    def __str__(self):
        return self.title
    
class Aboutcontent2(models.Model):
    title=models.CharField(max_length=100)
    para=models.CharField(max_length=500)
    image=models.ImageField(upload_to='bike')

    def __str__(self):
        return self.title

class Aboutcontent3(models.Model):
    title=models.CharField(max_length=100)
    para=models.CharField(max_length=500)
    image1=models.ImageField(upload_to='bike')
    image2=models.ImageField(upload_to='bike')
    image3=models.ImageField(upload_to='bike')
    image4=models.ImageField(upload_to='bike')

    def __str__(self):
        return self.title
    

#contact page
class contactcontent1(models.Model):
    image=models.ImageField(upload_to='bike')

    def __str__(self):
        return "Sell Section 2 Image"
    

#buypage

class Bike(models.Model):
    BRAND_CHOICES = [
        ('Yamaha', 'Yamaha'),
        ('Suzuki', 'Suzuki'),
        ('Royal Enfield', 'Royal Enfield'),
        ('OLA', 'OLA'),
        ('Bajaj', 'Bajaj'),
        ('Aprilia', 'Aprilia'),
    ]
    
    FUEL_TYPES = [
        ('Petrol', 'Petrol'),
        ('Electric', 'Electric'),
    ]

    OWNERSHIP_CHOICES = [
        ('1st Owner', '1st Owner'),
        ('2nd Owner', '2nd Owner'),
        ('3rd Owner', '3rd Owner'),
    ]

    brand = models.CharField(max_length=50, choices=BRAND_CHOICES)
    model_name = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    engine_cc = models.CharField(max_length=20)
    kilometers = models.PositiveIntegerField()
    fuel_type = models.CharField(max_length=20, choices=FUEL_TYPES)
    ownership = models.CharField(max_length=20, choices=OWNERSHIP_CHOICES)
    price = models.PositiveIntegerField()
    location = models.CharField(max_length=100)
    image = models.ImageField(upload_to='bikes/', blank=True, null=True)
    is_booked = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.year} {self.brand} {self.model_name} - ₹{self.price}"



#contactpage
class Contact(models.Model):
    REASON_CHOICES = [
        ('general', 'General Inquiry'),
        ('support', 'Support'),
        ('sales', 'Sales'),
        ('feedback', 'Feedback'),
    ]

    FIND_US_CHOICES = [
        ('google', 'Google'),
        ('friend', 'Friend'),
        ('advertisement', 'Advertisement'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20, blank=True)
    reason_to_contact = models.CharField(max_length=50, choices=REASON_CHOICES)
    how_did_you_find_us = models.CharField(max_length=50, choices=FIND_US_CHOICES)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.reason_to_contact}"
    


from django.db import models

class BikeDetails(models.Model):
    brand = models.CharField(max_length=100)
    model_name = models.CharField(max_length=100)
    variant = models.CharField(max_length=100, blank=True, null=True)
    year = models.IntegerField()
    registration_year = models.CharField(max_length=20, blank=True, null=True)
    kilometers = models.PositiveIntegerField()
    ownership = models.CharField(max_length=50)
    refurbished = models.BooleanField(default=False)
    registration_certificate = models.BooleanField(default=False)
    rto_state = models.CharField(max_length=100)
    rto_city = models.CharField(max_length=100)
    fuel_type = models.CharField(max_length=20)
    transmission = models.CharField(max_length=20)
    finance = models.BooleanField(default=False)
    insurance = models.BooleanField(default=False)
    warranty = models.BooleanField(default=False)
    location = models.CharField(max_length=100)
    price = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='bike_images/', null=True, blank=True)

    color = models.CharField(max_length=50)
    ignition_type = models.CharField(max_length=100)
    front_brake_type = models.CharField(max_length=100)
    rear_brake_type = models.CharField(max_length=100)
    abs = models.BooleanField(default=False)
    odometer = models.CharField(max_length=100, blank=True, null=True)
    wheel_type = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.year} {self.brand} {self.model_name}"


class Buydetail(models.Model):
       image1 = models.ImageField(upload_to='bike_images/')
       image2= models.ImageField(upload_to='bike_images/')
       image3= models.ImageField(upload_to='bike_images/')