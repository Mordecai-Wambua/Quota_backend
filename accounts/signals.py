# accounts/signals.py
from allauth.account.signals import user_logged_in
from django.dispatch import receiver
from django.utils import timezone


@receiver(user_logged_in)
def update_last_login_allauth(request, user, **kwargs):
    user.last_login = timezone.now()
    user.save(update_fields=["last_login"])


# from allauth.account.signals import user_logged_in as allauth_user_logged_in
# from django.dispatch import receiver
# from django.utils import timezone
#
# @receiver(allauth_user_logged_in)
# def update_last_login_allauth(request, user, **kwargs):
#     user.last_login = timezone.now()
#     user.save(update_fields=["last_login"])


# from django.contrib.auth.signals import user_logged_in
# from django.utils import timezone
#
#
# def update_last_login(sender, user, request, **kwargs):
#     user.last_login = timezone.now()
#     user.save(update_fields=["last_login"])
#
#
# user_logged_in.connect(update_last_login)
#
#
# from auth_kit.signals import user_logged_in as jwt_user_logged_in
# from django.utils import timezone
#
# def update_last_login(sender, user, request, **kwargs):
#     user.last_login = timezone.now()
#     user.save(update_fields=["last_login"])
#
# jwt_user_logged_in.connect(update_last_login)
