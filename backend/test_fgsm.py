import torch
import torchvision
import torchvision.transforms as transforms

from model import SimpleCNN
from fgsm import FGSM


# Load MNIST dataset
transform = transforms.Compose([
    transforms.ToTensor()
])

testset = torchvision.datasets.MNIST(
    root='./data',
    train=False,
    download=True,
    transform=transform
)

testloader = torch.utils.data.DataLoader(
    testset,
    batch_size=1,
    shuffle=True
)


from model import load_trained_model

model = load_trained_model()
model.eval()


# Create FGSM attacker
fgsm = FGSM(model)


epsilons = [0.05, 0.1, 0.2, 0.3]

total = 100


print("\n===== FGSM Attack Evaluation =====\n")


for eps in epsilons:

    correct_clean = 0
    correct_adv = 0

    for i, (image, label) in enumerate(testloader):

        if i >= total:
            break


        # Clean prediction
        output = model(image)
        _, pred_clean = torch.max(output,1)

        if pred_clean == label:
            correct_clean += 1


        # FGSM attack
        adv_image = fgsm.attack(image,label,eps)

        output_adv = model(adv_image)
        _, pred_adv = torch.max(output_adv,1)

        if pred_adv == label:
            correct_adv += 1


    clean_acc = correct_clean/total
    adv_acc = correct_adv/total


    print("Epsilon:",eps)
    print("Clean Accuracy:",clean_acc)
    print("Adversarial Accuracy:",adv_acc)
    print("---------------------------")