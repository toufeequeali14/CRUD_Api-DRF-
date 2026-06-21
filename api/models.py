from django.db import models

# Here I am creating models one for Location, Other for Item

class Location(models.Model):
    locationName = models.CharField(max_length=100, unique=True)

    def __str__(self):

        return self.locationName
    

class Item(models.Model):                       #itenName, itemLocation has foreign key, dateAdded
    itemName = models.CharField(max_length=100)
    date_added = models.DateField(auto_now_add=True)
    itemLocation = models.ForeignKey(Location, on_delete=models.CASCADE)

    def __str__(self):

        return self.itemName
    

