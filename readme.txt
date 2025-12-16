#Create Virtual Environment
create python -m venv venv

#Activate Virtual Environment
venv\Scripts\Activate

#This command records all installed packages and their exact versions.
pip freeze > requirements.txt

#this command will install all packages mentioned in requirements file
pip install -r requirements.txt
