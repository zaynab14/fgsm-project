import torch
import torch.nn as nn
import torchvision
import torchvision.transforms as transforms


class SimpleCNN(nn.Module):

    def __init__(self):

        super(SimpleCNN,self).__init__()

        self.conv1 = nn.Conv2d(1,32,3)
        self.conv2 = nn.Conv2d(32,64,3)

        self.pool = nn.MaxPool2d(2,2)

        self.fc1 = nn.Linear(1600,128)
        self.fc2 = nn.Linear(128,10)


    def forward(self,x):

        x = torch.relu(self.conv1(x))
        x = self.pool(x)

        x = torch.relu(self.conv2(x))
        x = self.pool(x)

        x = x.view(x.size(0),-1)

        x = torch.relu(self.fc1(x))
        x = self.fc2(x)

        return x


def load_trained_model():

    model = SimpleCNN()

    transform = transforms.Compose([
        transforms.ToTensor()
    ])

    trainset = torchvision.datasets.MNIST(
        root='./data',
        train=True,
        download=True,
        transform=transform
    )

    trainloader = torch.utils.data.DataLoader(
        trainset,
        batch_size=64,
        shuffle=True
    )

    optimizer = torch.optim.Adam(model.parameters(),lr=0.001)

    loss_fn = nn.CrossEntropyLoss()


    print("Training model...")

    for epoch in range(3):

        running_loss = 0

        for images,labels in trainloader:

            optimizer.zero_grad()

            outputs = model(images)

            loss = loss_fn(outputs,labels)

            loss.backward()

            optimizer.step()

            running_loss += loss.item()

        print("Epoch finished")


    print("Training complete")

    return model