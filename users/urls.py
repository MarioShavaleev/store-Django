from django.urls import path

from users.views import login, registration, profile, logout

app_name = 'users' # адрес будет users/login и users/registration

urlpatterns = [
    path('login/', login, name='login'),
    path('registration/', registration, name='registration'),
    path('profile/', profile, name='profile'),
    path('logout/', logout, name='logout'),
]
