
import os

from rest_framework import serializers
from .models import SiteProfile, Project, ContactMessage


class SiteProfileSerializer(serializers.ModelSerializer):
    hero_image = serializers.SerializerMethodField()
    about_image = serializers.SerializerMethodField()

    class Meta:
        model = SiteProfile
        fields = [
            "name",
            "role",
            "headline",
            "bio",
            "email",
            "location",
            "hero_image",
            "about_image",
        ]

    def _image_url(self, image):
        if not image:
            return None

        request = self.context.get("request")
        image_url = image.url

        if request:
            return request.build_absolute_uri(image_url)

        return image_url

    def get_hero_image(self, obj):
        custom_url = os.getenv("HERO_IMAGE_URL")

        if custom_url:
            return custom_url

        return self._image_url(obj.hero_image)

    def get_about_image(self, obj):
        custom_url = os.getenv("ABOUT_IMAGE_URL")

        if custom_url:
            return custom_url

        return self._image_url(obj.about_image)


class ProjectSerializer(serializers.ModelSerializer):
    cover_image = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = [
            "id",
            "title",
            "slug",
            "category",
            "description",
            "cover_image",
            "live_url",
            "github_url",
            "technologies",
            "featured",
            "display_order",
        ]

    def get_cover_image(self, obj):
        if not obj.cover_image:
            return None

        request = self.context.get("request")
        image_url = obj.cover_image.url

        if request:
            return request.build_absolute_uri(image_url)

        return image_url


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = [
            "name",
            "email",
            "subject",
            "message",
        ]

    def validate_name(self, value):
        value = value.strip()

        if len(value) < 2:
            raise serializers.ValidationError(
                "Please enter your full name."
            )

        return value

    def validate_message(self, value):
        value = value.strip()

        if len(value) < 10:
            raise serializers.ValidationError(
                "Please write at least 10 characters."
            )

        return value
