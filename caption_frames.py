from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import os

processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

folder = "frames"
for file in sorted(os.listdir(folder)):
    if file.endswith(".jpg"):
        path = os.path.join(folder, file)
        image = Image.open(path).convert("RGB")
        inputs = processor(image, return_tensors="pt")
        output = model.generate(**inputs)
        caption = processor.decode(output[0], skip_special_tokens=True)
        print(file)
        print(caption)
        print()