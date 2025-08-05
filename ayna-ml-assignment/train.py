import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
import wandb

# Define UNet (placeholder)
class UNet(nn.Module):
    def __init__(self):
        super(UNet, self).__init__()
        # TODO: implement UNet here

    def forward(self, x):
        return x  # TODO: forward pass

def train():
    wandb.init(project="ayna-assignment")

    model = UNet()
    optimizer = optim.Adam(model.parameters(), lr=1e-3)
    criterion = nn.CrossEntropyLoss()

    # TODO: create dataset and dataloader
    train_loader = DataLoader([], batch_size=4)

    for epoch in range(5):
        for i, data in enumerate(train_loader):
            # TODO: load inputs and labels
            inputs = torch.rand(1, 3, 224, 224)
            labels = torch.randint(0, 2, (1, 224, 224)).long()

            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            wandb.log({"loss": loss.item()})

        print(f"Epoch {epoch}: Loss {loss.item()}")

    torch.save(model.state_dict(), "unet_model.pth")

if __name__ == "__main__":
    train()
