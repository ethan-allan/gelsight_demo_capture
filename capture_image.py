import cv2

""" 
This code will write 'hello.jpg' to the directory the script is run in.
This code runs on Windows.
This code requires the opencv-python package to be installed.
"""

def saveframe(filepath):
    # Open Video device using OpenCV2 and Microsoft Media Foundation.
    cap = cv2.VideoCapture(1, cv2.CAP_MSMF)

    # Capture a frame
    ret, frame = cap.read()

    # Save the frame to a file
    status = cv2.imwrite(filepath, frame)

if __name__ == '__main__':
    saveframe('Hello.jpg')