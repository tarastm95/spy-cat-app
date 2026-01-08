import requests
from rest_framework import serializers
from django.conf import settings


def validate_cat_breed(breed_name):
    try:
        headers = {
            'x-api-key': settings.CAT_API_KEY
        }
        response = requests.get(
            'https://api.thecatapi.com/v1/breeds',
            headers=headers,
            timeout=5
        )
        response.raise_for_status()
        
        breeds_data = response.json()
        
        valid_breeds = []
        for breed in breeds_data:
            valid_breeds.append(breed['name'].lower())
            if breed.get('alt_names'):
                alt_names = breed['alt_names'].split(',')
                valid_breeds.extend([name.strip().lower() for name in alt_names])
        
        if breed_name.lower() not in valid_breeds:
            raise serializers.ValidationError(
                f"Breed '{breed_name}' not found in TheCatAPI. "
                f"Please use a valid cat breed."
            )
        
        return breed_name
        
    except requests.RequestException as e:
        raise serializers.ValidationError(
            "Could not verify breed via TheCatAPI. Please try again later."
        )

