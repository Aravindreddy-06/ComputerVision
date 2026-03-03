import cv2

image = cv2.imread("C:/Users/rebel/OneDrive/Pictures/Screenshots/image1-a.png")
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

cv2.imshow("Original image:", image)
cv2.imshow("Gray Scale image:", gray_image)

cv2.waitkey(0)
cv2.destroyAllWindows()

cv2.imwrite("grayscale_output.jpg", gray_image)
