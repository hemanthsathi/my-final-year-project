from django.shortcuts import render,redirect
from django.core.paginator import Paginator
from lightgbm import LGBMClassifier
from userapp.models import*
from django.contrib import messages
from django.conf import settings
from django.contrib import messages
from userapp.models import *
from adminapp.models import *
import urllib.request
import urllib.parse
import pandas as pd
from django.core.paginator import Paginator
 
import pickle
# Create your views here.
def admin_dashboard(request):
    all_users_count =  UserDetails.objects.all().count()
    pending_users_count = UserDetails.objects.filter(user_status = 'pending').count()
    rejected_users_count = UserDetails.objects.filter(user_status = 'Rejected').count()
    accepted_users_count = UserDetails.objects.filter(user_status = 'Accepted').count()
    datasets_count = UserDetails.objects.all().count()
    no_of_predicts = UserDetails.objects.all().count()
    messages.success(request,"login Successful")
    return render(request,'admin/admin-dashboard.html', {'a' : pending_users_count, 'b' : all_users_count, 'c' : rejected_users_count, 'd' : accepted_users_count, 'e' : datasets_count, 'f' : no_of_predicts})
 
def admin_dataset_btn(req):
    messages.success(req, 'Dataset Total:6442 files uploaded successfully')
    return redirect('admin_uploaddataset')
 
def pending_users(request):
    users=UserDetails.objects.filter(user_status="pending")
    context={"u":users}
    return render(request,'admin/admin-pendingusers.html',context)
 
def all_users(request):
    a = UserDetails.objects.all()
    paginator = Paginator(a, 5)
    page_number = request.GET.get('page')
    post = paginator.get_page(page_number)
    return render(request,'admin/admin-allusers.html',{'all':post})
 
 
def accept_user(request, id):
    return redirect(request,'admin/pending_users')
 
def reject_user(request, id):
    return redirect('requestpending_users')
 
def delete_user(request, id):
    return redirect('all_users')
 
 
 
def delete_dataset(request, id):
    dataset = Upload_dataset_model.objects.get(user_id = id).delete()
    messages.warning(request, 'Dataset was deleted..!')
    return redirect('viewdataset')
 
def adminlogout(request):
    return redirect('admin_login')
 
def upload_dataset(request):
    if request.method == 'POST':
        file = request.FILES['data_file']
        file_size = str((file.size)/1024) +' kb'
        Upload_dataset_model.objects.create(File_size = file_size, Dataset = file)
        messages.success(request, 'Your dataset was uploaded..')
    return render(request,'admin/admin-uploaddataset.html')
 
def viewdataset(request):
    dataset = Upload_dataset_model.objects.all()
    paginator = Paginator(dataset, 5)
    page_number = request.GET.get('page')
    post = paginator.get_page(page_number)
    return render(request,'admin/admin-viewdataset.html', {'data' : dataset, 'user' : post})
 
def view_view(request):
    data = Upload_dataset_model.objects.last()
    print(data,type(data),'sssss')
    file = str(data.Dataset)
    df = pd.read_csv(f'./media/{file}')
    table = df.to_html(table_id='data_table')
    return render(request,'admin/admin-view-view.html', {'t':table})
 
 
 
from django.shortcuts import render
# LGBM-Light Gradient Boosting Machine
from lightgbm import LGBMClassifier  # Import the LightGBM classifier
 
def LGBM1(request):
    return render(request, 'admin/lgbm.html')
 
def LGBM_btn(request):
    dataset = Upload_dataset_model.objects.last()
   
    # Load dataset (adjust the file path as necessary)
   
   
from django.shortcuts import render
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from lightgbm import LGBMClassifier
import pickle

def LGBM_btn(request):
    # Load dataset
    data = pd.read_csv(r"C:/Users/heman/OneDrive\Desktop/motor_fault_detection/motor.csv")

    # Define features and target
    X = data[['Power', 'Current', 'Temp']]  # Feature columns
    y = data['Status']                     # Target column

    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Initialize and train the LightGBM model
    lgbm = LGBMClassifier()
    lgbm.fit(X_train, y_train)

    # Predict on test data
    y_pred_lgbm = lgbm.predict(X_test)

    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred_lgbm)
    precision = precision_score(y_test, y_pred_lgbm)
    recall = recall_score(y_test, y_pred_lgbm)
    f1 = f1_score(y_test, y_pred_lgbm)

    # Pass metrics to the template
    context = {
        'accuracy': round(accuracy, 2),
        'precision': round(precision, 2),
        'recall': round(recall, 2),
        'f1_score': round(f1, 2),
    }

    return render(request, 'admin/lgbm.html', context)





#XGBOOST
from django.shortcuts import render
from django.contrib import messages
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, f1_score, recall_score
from sklearn.model_selection import cross_val_score
import pickle
from .models import Upload_dataset_model, KNN_ALGO ,LGBM # Adjust the import according to your project structure

def knn(request):
    return render(request, 'admin/knn.html')

# def knn_btn(request):
#     dataset = Upload_dataset_model.objects.last()
    
    # Load the dataset
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.neighbors import KNeighborsClassifier
from django.shortcuts import render

def knn_btn(request):
    # Load dataset
    data = pd.read_csv(r"C:/Users/heman/OneDrive/Desktop/motor_fault_detection/motor.csv")

    # Define features and target
    X = data[['Power', 'Current', 'Temp']]  # Feature columns
    y = data['Status']                     # Target column

    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Initialize and train the KNN model
    knn = KNeighborsClassifier(n_neighbors=5)  # n_neighbors can be tuned for optimal performance
    knn.fit(X_train, y_train)

    # Predict on test data
    y_pred_knn = knn.predict(X_test)

    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred_knn)
    precision = precision_score(y_test, y_pred_knn)
    recall = recall_score(y_test, y_pred_knn)
    f1 = f1_score(y_test, y_pred_knn)

    # Pass metrics to the template
    context = {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1': f1
    }

    # Render the template with the metrics
    return render(request, 'admin/knn.html', context)

 
 
 
 

 

def admin_graph(request):
  
 
    details = KNN_ALGO.objects.last()
    knn = details.Accuracy
 
    deatails1 = LGBM.objects.last()
    lg = deatails1.Accuracy
 
   
 
    print('lgbm','knn')
    print(details, deatails1)
    return render(request,'admin/admin-graph.html',{'knn':knn,'lg':lg})
 
def user_feedbacks(request):
    feed = UserFeedbackModels.objects.all()
 
    return render(request,'admin/admin-feedbacks.html',{'back':feed})
 
def user_sentiment(request):
    feed = UserFeedbackModels.objects.all()
    return render(request,'admin/admin-sentimentanalysis.html',{'back':feed})
 
def user_graph(request):
    positive = UserFeedbackModels.objects.filter(sentment = 'positive').count()
    very_positive = UserFeedbackModels.objects.filter(sentment = 'very positive').count()
    negative = UserFeedbackModels.objects.filter(sentment = 'negative').count()
    very_negative = UserFeedbackModels.objects.filter(sentment = 'very negative').count()
    neutral = UserFeedbackModels.objects.filter(sentment = 'neutral').count()
    context ={
        'vp': very_positive, 'p':positive, 'n':negative, 'vn':very_negative, 'ne':neutral
    }
    return render(request,'admin/admin-feedback-graph.html',context)
 
def Admin_Reject_Btn(request, x):
    user=UserDetails.objects.get(user_id=x)
    user.user_status="Rejected"
    messages.success(request,"Status Changed  Successfully")
 
    user.save()
    messages.warning(request,"rejected")
 
    return redirect("admin_pendingusers")
 
def Admin_Accept_Button(request,x):
    user=UserDetails.objects.get(user_id=x)
    user.user_status="Accepted"
    messages.success(request,"Status Changed Successfully")
 
    user.save()
    messages.warning(request,"Accepted")
 
    return redirect("pending_users")
 
def Change_Status(request,id):
    # user_id=req.session["User_id"]
    user=UserDetails.objects.get(user_id=id)
    if user.user_status=="Accepted":
        user.user_status=="Rejected"
        user.save()
        messages.success(request,"Status Changed Successfully")
 
        return redirect("all_users")
   
    else:
        user.user_status="Accepted"
        user.save()
        messages.success(request,"Status Successfully Changed")
 
        return redirect("all_users")
   
def delete_User(request,id):
    UserDetails.objects.get(user_id=id).delete()
    messages.info(request,"Deleted")
 
    return redirect("all_users")
 
 