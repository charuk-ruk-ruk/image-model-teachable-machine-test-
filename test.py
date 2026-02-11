import cv2

def test_camera(index, backend_name, backend_id):
    print(f"Testing Camera Index {index} with {backend_name}...")
    cap = cv2.VideoCapture(index, backend_id)
    
    if not cap.isOpened():
        print(f"❌ Failed to open Camera {index} with {backend_name}")
        return
    
    # Try to read a frame
    ret, frame = cap.read()
    if ret:
        print(f"✅ SUCCESS! Camera {index} is working with {backend_name}!")
        cv2.imshow(f"Camera {index} ({backend_name})", frame)
        cv2.waitKey(2000) # Show for 2 seconds then close
        cv2.destroyAllWindows()
    else:
        print(f"⚠️ Camera {index} opened, but returned a BLACK/EMPTY frame.")
    
    cap.release()

# Test standard driver (MSMF) on index 0 and 1
test_camera(0, "Default (MSMF)", cv2.CAP_MSMF)
test_camera(1, "Default (MSMF)", cv2.CAP_MSMF)

# Test DirectShow driver (DSHOW) on index 0 and 1
test_camera(0, "DirectShow", cv2.CAP_DSHOW)
test_camera(1, "DirectShow", cv2.CAP_DSHOW)

print("\n--- Test Finished ---")