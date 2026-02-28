from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, UploadFile, File
import torch
import torchvision.transforms as transforms
from PIL import Image
import io
import base64

from model import load_trained_model
from fgsm import FGSM


# Initialize FastAPI
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Load trained model once (server startup)
print("Loading trained model...")
model = load_trained_model()
model.eval()

# Initialize FGSM attacker
fgsm = FGSM(model)

print("Model loaded successfully")


# ----------------------------
# Image Preprocessing Function
# ----------------------------

def preprocess_image(image_bytes):

    # Convert uploaded image to grayscale
    image = Image.open(io.BytesIO(image_bytes)).convert('L')

    transform = transforms.Compose([
        transforms.Resize((28,28)),
        transforms.ToTensor()
    ])

    image = transform(image)

    # Add batch dimension
    image = image.unsqueeze(0)

    return image


# ----------------------------
# Convert Tensor Image → Base64
# ----------------------------

def image_to_base64(tensor_image):

    image = tensor_image.squeeze().detach().numpy()

    image = (image * 255).astype('uint8')

    pil_img = Image.fromarray(image)

    buffer = io.BytesIO()

    pil_img.save(buffer, format="PNG")

    img_str = base64.b64encode(buffer.getvalue()).decode()

    return img_str


# ----------------------------
# Home Endpoint
# ----------------------------

@app.get("/")
def home():

    return {"message": "FGSM API Running"}


# ----------------------------
# FGSM Attack Endpoint
# ----------------------------

@app.post("/attack")
async def attack(file: UploadFile = File(...), epsilon: float = 0.1):

    # File validation
    if file.content_type not in ["image/png","image/jpeg","image/jpg"]:
        return {
            "error":"Only PNG and JPEG images allowed"
        }


    image_bytes = await file.read()

    image = preprocess_image(image_bytes)


    output = model(image)
    _, clean_pred = torch.max(output,1)

    label = clean_pred


    adv_image = fgsm.attack(image,label,epsilon)


    output_adv = model(adv_image)
    _, adv_pred = torch.max(output_adv,1)


    base64_img = image_to_base64(adv_image)


    success = clean_pred.item() != adv_pred.item()


    return {

        "clean_prediction": int(clean_pred.item()),

        "adversarial_prediction": int(adv_pred.item()),

        "adversarial_image": base64_img,

        "attack_success": success

    }