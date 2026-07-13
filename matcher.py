import cv2
import os

def recognize_currency(uploaded_image_path, reference_folder="images"):
    orb = cv2.ORB_create()

    uploaded = cv2.imread(uploaded_image_path, 0)

    kp1, des1 = orb.detectAndCompute(uploaded, None)

    best_match = None
    max_matches = 0

    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)

    for file in os.listdir(reference_folder):

        path = os.path.join(reference_folder, file)

        reference = cv2.imread(path, 0)

        kp2, des2 = orb.detectAndCompute(reference, None)

        if des1 is None or des2 is None:
            continue

        matches = bf.match(des1, des2)

        matches = sorted(matches, key=lambda x: x.distance)

        if len(matches) > max_matches:
            max_matches = len(matches)
            best_match = file

    return best_match, max_matches