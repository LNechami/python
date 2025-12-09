import numpy as np
import matplotlib.pyplot as plt

# יצירת תמונה בגודל 200x200 פיקסלים
image = np.zeros((200, 200, 3), dtype=np.uint8)

# צבעים
road_color = [50, 50, 50]  # אפור
crosswalk_color = [255, 255, 255]  # לבן

# ציור הכביש
image[100:, :] = road_color

# ציור מעבר החצייה (לבן)
crosswalk_width = 10
for i in range(5):
    start = 30 + i * 25
    image[150:150 + crosswalk_width, start:start + 15] = crosswalk_color

# שמירה של התמונה בקובץ JPG
plt.imsave("road_with_crosswalk.jpg", image)

# הצגת התמונה
plt.imshow(image)
plt.axis('off')  # להסיר את צירי הקואורדינטות
plt.show()

