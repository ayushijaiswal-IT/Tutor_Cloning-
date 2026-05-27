"""
URL configuration for tutor_gen1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from development import  views

urlpatterns = {
    path('admin/', admin.site.urls),
    path('', views.loadpage),
    path('homeurl',views.loadpage),
    path('abouturl',views.loadaboutpage),
    path('serviceurl',views.loadservicepage),
    path('careerurl',views.loadcareerpage),
    path('signinurl',views.loadloginpage),
    path('signupurl',views.loadregistrationpage),
    path('contacturl',views.loadcontactpage),
    path('tutorsignupurl',views.loadtutorsignuppage),
    path('schoolsignupurl',views.loadschoolsignuppage),
    path('collegesignupurl',views.loadcollegesignuppage),
    path('tutordashboardurl',views.loadtutordashboardpage),
    path('schooldashboardurl',views.loadschooldashboardpage),
    path('companyloginurl',views.loadcompanyloginpage),
    path('companydashboardurl',views.loadcompanydashboardpage),



    #tutorsignupdbcode
    path('tutorsignupdbcode',views.tutorsignupdb),
    path('schoolsignupdbcode',views.schoolsignupdb),
    path('collegesignupdbcode',views.collegesignupdb),
    path('signindbcode',views.signindb),
    path('orderrobourl', views.clonerequest),
    path('orderdburl', views.orderclonedb),
    path('ordertutorurl', views.tutorrequest),
    path('tutororderdburl', views.ordertutordb),
    path('complainurl', views.complain),
    path('tutorcomplaindburl', views.tutorcomplaindb),
    path('studentcomplainurl', views.studentcomplain),
    path('studentcomplaindburl', views.studentcomplaindb),
    path('companylogindbcode',views.companylogindb),
    path('cmp_pwd_settingurl',views.companypassword),
    path('cmp_pass',views.loadCmpPasswordCode),
    path('tutor_pwd_settingurl',views.tutorpassword),
    path('tutor_pass',views.loadTutorPasswordCode),
    path('school_pwd_settingurl',views.schoolpassword),
    path('school_pass',views.loadSchoolPasswordCode),
    path('college_pwd_settingurl',views.collegepassword),
    path('college_pass',views.loadCollegePasswordCode),
    path('viewclonerequesturl',views.loadtutorrequest),
    path('viewstudentrequesturl',views.loadstudentrequest),
    path('viewtutorcomplainurl',views.loadtutorcomplain),
    path('viewstudentcomplainurl',views.loadstudentcomplain),
    path('deleteaccurl',views.deleteaccount),
    path('deletetutoraccdb',views.deletetutoraccdbcode),
}
