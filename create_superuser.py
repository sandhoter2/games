#!/usr/bin/env python
"""
Script to create the superuser with specified credentials
Email: vijay.tibco33@gmail.com
Password: superuser@123
"""

import os

import django

# Setup Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "motion_fighter_backend.settings")
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()


def create_superuser():
    email = "vijay.tibco33@gmail.com"
    password = "superuser@123"
    first_name = "Vijay"
    last_name = ""

    if User.objects.filter(email=email).exists():
        print(f"⚠️  Superuser with email {email} already exists!")
        user = User.objects.get(email=email)
        print(f"   ID: {user.id}")
        print(f"   Is superuser: {user.is_superuser}")
        print(f"   Is staff: {user.is_staff}")
        return user
    else:
        user = User.objects.create_superuser(
            email=email, password=password, first_name=first_name, last_name=last_name
        )
        print(f"✅ Superuser created successfully!")
        print(f"   Email: {email}")
        print(f"   Password: {password}")
        print(f"   ID: {user.id}")
        return user


if __name__ == "__main__":
    create_superuser()
