from .import views
from django.urls import path,include

urlpatterns = [
    path('',views.home_page,name='home_page'),
    path('admin_home',views.admin_home,name='admin_home'),
    path('teacher_home',views.teacher_home,name='teacher_home'),
    path('course',views.course,name='course'),
    path('add_course',views.add_course,name='add_course'),
    path('student',views.student,name='student'),
    path('add_student',views.add_student,name='add_student'),
    path('show_student',views.show_student,name='show_student'),
    path('edit_student/<int:pk>',views.edit_student,name='edit_student'),
    path('edit/<int:p>',views.edit,name='edit'),
    path('delete_student/<int:id>',views.delete_student,name='delete_student'),
    path('show_teacher',views.show_teacher,name='show_teacher'),
    path('login_page',views.login_page,name='login_page'),
    path('login_fun',views.login_fun,name='login_fun'),
    path('signup_page',views.signup_page,name='signup_page'),
    path('logout_fun',views.logout_fun,name='logout_fun'),
    path('signup_user',views.signup_user,name='signup_user'),
    path('delete_teacher/<int:id>',views.delete_teacher,name='delete_teacher'),
    path('profile_card/<int:id>',views.profile_card,name='profile_card'),
    path('edit_teacher/<int:pk>',views.edit_teacher,name='edit_teacher'),
    path('edit_profile/<int:p>',views.edit_profile,name='edit_profile')
]

