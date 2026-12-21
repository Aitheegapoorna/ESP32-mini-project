Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> 
=================================================== RESTART: C:/Users/Dell/AppData/Local/Programs/Python/Python312/sleep_detection.py ==================================================
SLEEP DETECTION PROJECT
Python Libraries Loaded Successfully
>>> 
... import cv2
... 
... camera = cv2.VideoCapture(0)
... 
... while True:
...     ret, frame = camera.read()
... 
...     if not ret:
...         print("Camera not detected")
...         break
... 
...     cv2.imshow("Sleep Detection - Webcam", frame)
... 
...     if cv2.waitKey(1) & 0xFF == ord('q'):
...         break
... 
... camera.release()
... cv2.destroyAllWindows()
