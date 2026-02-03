import cv2
import mediapipe as mp

#  venv\Scripts\activate
#  python launch.py  

mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands
mp_face_mesh = mp.solutions.face_mesh

#images
image_base = cv2.imread('base.jpg')
image_4doigts = cv2.imread('4.jpg')
image_bouche_ouverte = cv2.imread('bouche.jpg')

if image_base is None or image_4doigts is None or image_bouche_ouverte is None:
    print("Erreur : Impossible de charger l'une des images.")
    exit()

mains = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
visage = mp_face_mesh.FaceMesh(min_detection_confidence=0.7)

capture = cv2.VideoCapture(0)

TAILLE_FENETRE = (800, 800)

while capture.isOpened():
    succes, image_cam = capture.read()
    if not succes:
        break

    image_cam = cv2.flip(image_cam, 1)
    image_rgb = cv2.cvtColor(image_cam, cv2.COLOR_BGR2RGB)

    resultats_mains = mains.process(image_rgb)
    resultats_visage = visage.process(image_rgb)

    nombre_doigts = 0
    bouche_ouverte = False

    if resultats_mains.multi_hand_landmarks:
        for repere_main in resultats_mains.multi_hand_landmarks:
            points = repere_main.landmark
            bouts = [8, 12, 16, 20]
            articulations = [6, 10, 14, 18]
            
            for bout, art in zip(bouts, articulations):
                if points[bout].y < points[art].y:
                    nombre_doigts += 1
            
            mp_drawing.draw_landmarks(image_cam, repere_main, mp_hands.HAND_CONNECTIONS)

    if resultats_visage.multi_face_landmarks:
        for repere_visage in resultats_visage.multi_face_landmarks:
            points = repere_visage.landmark
            levre_sup = points[13].y
            levre_inf = points[14].y
            
            if abs(levre_inf - levre_sup) > 0.04:
                bouche_ouverte = True

    if bouche_ouverte:
        affichage = image_bouche_ouverte
    elif nombre_doigts >= 4:
        affichage = image_4doigts
    else:
        affichage = image_base

    rendu_final = cv2.resize(affichage, TAILLE_FENETRE)

    cv2.imshow("Detection (Appuyez sur Echap pour quitter)", image_cam)
    cv2.imshow("Rendu", rendu_final)

    if cv2.waitKey(1) & 0xFF == 27:
        break

capture.release()
cv2.destroyAllWindows()