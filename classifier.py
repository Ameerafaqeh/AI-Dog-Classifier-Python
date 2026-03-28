import torch
from torchvision import models, transforms
from PIL import Image


def classifier(img_path, model_name):

    # اختيار الموديل
    if model_name == "resnet":
        model = models.resnet18(pretrained=True)
    elif model_name == "alexnet":
        model = models.alexnet(pretrained=True)
    elif model_name == "vgg":
        model = models.vgg16(pretrained=True)
    else:
        return "unknown"

    model.eval()

    # تجهيز الصورة
    preprocess = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor()
    ])

    image = Image.open(img_path).convert("RGB")
    image = preprocess(image)
    image = image.unsqueeze(0)

    # التنبؤ
    with torch.no_grad():
        output = model(image)

    _, index = torch.max(output, 1)

    # قراءة labels
    with open("imagenet1000_clsid_to_human.txt") as f:
        labels = [line.strip() for line in f.readlines()]

    return labels[index.item()]