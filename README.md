# App Documentation

## Development Exercise:

 Make an API using FastApi written on Python. 
 The API must have:

   - a POST request with a boolean parameter that 
   answers the date time in format "yyyy:mm:dd hh:mm:ss" if the parameter is true,
   or "yyyy:mm:dd" if the parameter is false.

   - a GET request that obtains the value from a counter which counts how many times any of the endpoints were called.

 Extra requirements expected:

   - It must be Dockerized
   - It must be uploaded to a private Github Repository to be shared
   - You must use Pydantic and set every data type accordingly
   - The counter must be implemented in a SqLite Database
   - It must have a solid folder structure and readme

   ## How to use the App:

To run the app for the first time, you will need to create the database for the app to run correctly. Conveniently, there is a tool for that included here. Just go to the DB_Builder folder and run the "db_builder.py" script, and it will create the Database for you.

Then, since this is a Dockerized app, you can just run these following commands(the first to build the Docker Image, and the second to run the app):

'''
{
  docker build -t appimage .

  docker run -p 8000:8000 --name appcontainer appimage
}
'''

Once your app is running, you can just click on the following link to the FastAPI UGUI to use the app:

http://127.0.0.1:8000/docs
 