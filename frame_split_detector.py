import cv2
from pathlib import Path
import numpy as np
from datetime import timedelta
color_to_detect = (142,171,193) # BGR  
close_enough = 50

detected_latch = False


detect_pos = (10,700)
input_path = Path('../videos/bad-apple_edited_create-power-grid.mp4')
save_path = Path('../videos/frames/create-power-grid/')

save_path.mkdir(exist_ok=True, parents=True)

video = cv2.VideoCapture(input_path)

frame_number = 0
found_frames = 0


def get_close_enough(color, wanted, range):
    return np.allclose(color, wanted, rtol=0, atol=range)

while True:
    frame_number += 1
    ret, frame = video.read()
    
    # for finding colors and the pos of what to detect
    
    # print(frame[detect_pos[0], detect_pos[1]])
    # print(frame_number)
    # cv2.imshow('blank', frame)
    # cv2.waitKey(0)
    
    if not ret:
        print(f'end of file: {frame_number}')
        break
    
    if get_close_enough(frame[detect_pos[0], detect_pos[1]], color_to_detect, close_enough):
        if detected_latch == False:
            video_time = video.get(cv2.CAP_PROP_POS_MSEC)
            found_frames += 1
            cv2.imwrite(save_path/f"frame_{found_frames}.png", frame)
            print(f'found frame {found_frames} at {timedelta(milliseconds=video_time)}/{frame_number}')
            detected_latch = True
    else:
        detected_latch = False
        


video.release()
cv2.destroyAllWindows()