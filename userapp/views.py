from django.shortcuts import render,redirect
import urllib.parse   #for send SMS
import urllib.request #for send SMS
import time
import random
from userapp.models import * # * will import everything
from django.conf import settings
from django.core.files.storage import default_storage
from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import pandas as pd
import imblearn
from imblearn.over_sampling import SMOTE
from sklearn.metrics import r2_score
from sklearn.metrics import mean_squared_error, mean_absolute_error
import numpy as np
from xgboost import XGBClassifier


from django.contrib import messages
import pickle
from adminapp.models import *
import joblib
 

 
 
def user_profile(request):
    views_id = request.session['user_id']
    user = UserDetails.objects.get(user_id = views_id)
    if request.method =='POST':
        username = request.POST.get('full_name')
        email = request.POST.get('email_address')
        phone = request.POST.get('Phone_number')
        password = request.POST.get('pass')
        date = request.POST.get('date')
        print(username, email, phone, password,  'data')
 
        user.user_username = username
        user.user_email = email
        user.user_contact = phone
        user.user_password = password
 
        if len(request.FILES)!= 0:
            image = request.FILES['image']
            user.user_image = image
            user.user_username = username
            user.user_email = email
            user.user_contact = phone
            user.user_password = password
            user.save()
            messages.success(request, 'Updated Successfully...!')
 
        else:
            user.user_username = username
            user.user_email = email
            user.user_contact = phone
            user.user_password = password
            user.save()
            messages.success(request, 'Updated Successfully...!')
 
    return render(request,'user/profile.html', {'i':user})
 
def user_about(request):
    return render(request,'user/about.html')
 
def user_admin(request):
    admin_email= "admin@gmail.com"
    admin_password="admin"
    if request.method=="POST":
        admin_e=request.POST.get("admin_email")
        admin_p=request.POST.get("admin_password")
        if (admin_e==admin_email and admin_p==admin_password):
            messages.success(request,'login successfull')
            return redirect("admin_dashboard")
        else:
            messages.error(request,"login credentials was incorrect....")
            return redirect("user_admin")
   
    return render(request,'user/admin.html')
   
 
def user_contact(request):
    return render(request,'user/contact.html')
 
def user_dashboard(request):
    prediction_count =  UserDetails.objects.all().count()
    user_id = request.session["user_id"]
    user = UserDetails.objects.get(user_id = user_id)
    return render(request,'user/user-dashboard.html', {'predictions' : prediction_count, 'la' : user})
 
def user_feedback(request):
    views_id = request.session['user_id']
    user = UserDetails.objects.get(user_id = views_id)
    if request.method == 'POST':
        u_feedback = request.POST.get('feedback')
        u_rating = request.POST.get('rating')
        if not user_feedback:
            return redirect('')
        sid=SentimentIntensityAnalyzer()
        score=sid.polarity_scores(u_feedback)
        sentiment=None
        if score['compound']>0 and score['compound']<=0.5:
            sentiment='positive'
        elif score['compound']>=0.5:
            sentiment='very positive'
        elif score['compound']<-0.5:
            sentiment='very negative'
        elif score['compound']<0 and score['compound']>=-0.5:
            sentiment='negative'
        else :
            sentiment='neutral'
        messages.success(request,'Feedback sent successfully')
 
        print(sentiment)
        user.star_feedback=u_feedback
        user.star_rating = u_rating
        user.save()
        UserFeedbackModels.objects.create(user_details = user, star_feedback = u_feedback, star_rating = u_rating, sentment= sentiment)
    rev=UserFeedbackModels.objects.filter()
   
    return render(request,'user/user-feedback.html')
 
def user_forgotpassword(request):
    return render(request,'user/user-forgotpwd.html')
 
def user_index(request):
    return render(request,'user/user-index.html')
 
def user_login(request):
    if request.method == 'POST':
        email = request.POST.get('user_email')
        password = request.POST.get('user_password')
        print(email, password,'data')
        try:
            user = UserDetails.objects.get(user_email = email, user_password = password)
            print(user)
           
            if user.user_password ==  password :
                if user.user_status == 'Accepted':                    
                        messages.success(request,'login successfull')
                        request.session['user_id'] = user.user_id
                        print('login sucessfull')
                        # user.no_of_times_login += 1
                        user.save()
                        return render(request,'user/user-dashboard.html')
                        # return redirect('user/user-dashboard.html')
                   
                elif user.user_password ==  password and user.user_status == 'Rejected':
                    messages.warning(request,"you account is rejected")
                else:
                    messages.info(request,"your account is in pending")
            else:
                 messages.error(request,'Login credentials was incorrect...')    
        except:
           
            messages.error(request,'Login credentials was incorrect...')    
 
            print(';invalid credentials')
            print('exce ')
            return redirect('user_login')
       
    return render(request,'user/user-login.html')
 



# from sklearn.model_selection import train_test_split
# from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
# from django.shortcuts import render, redirect

# def user_prediction(request):
#     if request.method == 'POST':
#         try:
#             # Extract form data and convert appropriately
#             Power = float(request.POST.get('power'))
#             Current = float(request.POST.get('current'))
#             Temp = int(request.POST.get('temp'))
#             # Status = int(request.POST.get('Status'))
            
            
#         except ValueError as e:
#             print(f"Value error: {e}")
#             return redirect('error_page')

#         # Load the dataset for training (assuming CSV format)
#         df = pd.read_csv('E:/motor_fault_detection/Motor_fault_dataset/motor.csv')

#         # Data preprocessing
#         # df['gender'] = df['gender'].map({'Male': 1, 'Female': 0})
#         # df['Residence_type'] = df['Residence_type'].map({'Urban': 1, 'Rural': 0})
#         # df['smoking_status'] = df['smoking_status'].map({'never smoked': 0, 'formerly smoked': 1, 'smokes': 2, 'Unknown': 3})

#         # Split the data into features (X) and target (y)
#         X = df.drop('Status', axis=1)
#         y = df['Status']

#         # Train-test split
#         X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#         # Initialize and train the XGBoost model
#         lgbm_model = XGBClassifier(random_state=42)
#         lgbm_model.fit(X_train, y_train)

#         # Prepare input data for prediction
#         input_data = pd.DataFrame([[Power, Current, Temp]], columns=X.columns)

#         # Make the prediction
#         prediction = lgbm_model.predict(input_data)[0]

#         # Evaluate model performance
#         accuracy = round(accuracy_score(y_test, lgbm_model.predict(X_test)) * 100, 2)
#         precision = round(precision_score(y_test, lgbm_model.predict(X_test), average='macro') * 100, 2)
#         recall = round(recall_score(y_test, lgbm_model.predict(X_test), average='macro') * 100, 2)
#         f1 = round(f1_score(y_test, lgbm_model.predict(X_test), average='macro') * 100, 2)

#         # Store metrics and results in session
#         request.session['acr'] = accuracy
#         request.session['pre'] = precision
#         request.session['rec'] = recall
#         request.session['f'] = f1
#         request.session['result'] = int(prediction)

#         return redirect('user_result')

#     return render(request, 'user/prediction.html')


import pickle
import pandas as pd
from django.shortcuts import render

import pickle
import pandas as pd
from django.shortcuts import render

def user_prediction(request):
    # Initialize prediction result variable
    prediction_result = None

    if request.method == "POST":
        try:
            # Extract input values from the POST request
            power = float(request.POST.get('Power'))
            current = float(request.POST.get('Current'))
            temp = float(request.POST.get('Temp'))

            # Load the pre-trained LightGBM model
            model_path = r"lgbm_model.pkl"  # Correct path to your model
            with open(model_path, 'rb') as model_file:
                model = pickle.load(model_file)

            # Ensure that the model is an instance of LGBMClassifier
            if not hasattr(model, 'predict'):
                raise ValueError("Loaded model is not a valid LGBMClassifier.")

            # Prepare input data for prediction (features)
            input_data = pd.DataFrame([[power, current, temp]], columns=['Power', 'Current', 'Temp'])

            # Predict using the loaded model
            prediction = model.predict(input_data)

            # Map prediction result to readable status (assuming binary classification: 0 = Faulty, 1 = Normal)
            prediction_result = "Normal" if prediction[0] == 1 else "Faulty"
            return render(request, 'user/prediction.html', {'prediction': prediction_result})
        except Exception as e:
            prediction_result = f"Error: {str(e)}"
            print(prediction_result)

    return render(request, 'user/prediction.html')

 


   
 
def user_register(req):
    if req.method == "POST":
        username=req.POST.get("register_username")
        email=req.POST.get("register_email")
        password=req.POST.get("register_password")
        contact=req.POST.get("register_contact")
        profile=req.FILES["register_choosefile"]
        print(req)
        print(username,email,password,contact,profile,"register")
        # otp=str(random.randint(1000,9999))
        # print(otp, "generate otp")
        try:
            user_data = UserDetails.objects.get(user_email=email)
            return redirect("user_login")
        except:
            # mail_message=f"register successfully \nYour four digit pin is below \n {otp}"
            # print(mail_message)
            # send_mail("student password",mail_message,settings.EMAIL_HOST_USER, [email]) #we take the register name variable in this case which is "email"
            # #send SMS
            # sendSMS(username, otp, contact)
 
            UserDetails.objects.create(user_username=username, user_email=email, user_password=password, user_contact=contact,user_image=profile)
           # req.session["user_email"] = email
            return redirect ("user/user-login.html")
 
    return render(req,'user/register.html')
 
def userlogout(request):
    view_id = request.session["user_id"]
    user = UserDetails.objects.get(user_id = view_id)
    t = time.localtime()
    user.last_login_time = t
    current_time = time.strftime('%H:%M:%S', t)
    user.last_login_time = current_time
    current_date = time.strftime('%Y-%m-%d')
    user.last_login_date = current_date
    user.save()
    messages.info(request, 'You are logged out..')
    # print(user.Last_Login_Time)
    # print(user.Last_Login_Date)
    return redirect('user_login')
 
 
 
 
