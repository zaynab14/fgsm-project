import torch

class FGSM:

    def __init__(self,model):

        self.model = model

    def attack(self,image,label,epsilon):

        image.requires_grad = True

        output = self.model(image)

        loss = torch.nn.functional.cross_entropy(output,label)

        self.model.zero_grad()

        loss.backward()

        data_grad = image.grad.data

        sign_data_grad = data_grad.sign()

        perturbed_image = image + epsilon*sign_data_grad

        perturbed_image = torch.clamp(perturbed_image,0,1)

        return perturbed_image