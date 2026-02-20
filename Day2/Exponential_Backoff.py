#implementing a exponential backoff strategy that doubles the wait time between retries , starting from 1 second but stop after 5 retries

from time import time
import time



wait_time=1  #initial wait time in seconds
max_retries=5  #maximum number of retries
attempt=0  #current attempt count 


while attempt < max_retries:
       print("Attempt",attempt +1,"-wait time",wait_time)
       time.sleep(wait_time)  #simulate wait time
       wait_time *= 2  #double the wait time
       attempt += 1  #increment the attempt count
       
       