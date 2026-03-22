import persistence as db
import os

# Cleanup search if exists
if os.path.exists("media_data.json"):
    os.remove("media_data.json")

# Test 1: Add media
db.add_media("Test Video", "https://youtube.com/test", "Education", "Video")
data = db.load_data()
assert len(data) == 1
assert data[0]['title'] == "Test Video"
print("Test 1 Passed: Media added successfully.")

# Test 2: Add image
db.add_media("Test Image", "https://example.com/image.jpg", "Travel", "Image")
data = db.load_data()
assert len(data) == 2
assert data[1]['type'] == "Image"
print("Test 2 Passed: Image added successfully.")

# Test 3: Delete media
db.delete_media(0)
data = db.load_data()
assert len(data) == 1
assert data[0]['title'] == "Test Image"
print("Test 3 Passed: Media deleted successfully.")

# Cleanup
if os.path.exists("media_data.json"):
    os.remove("media_data.json")

print("All Persistence Tests Passed!")
