import torch
import torchvision.models as models
import torchvision.transforms as transforms
from PIL import Image
import numpy as np
import os

class FeatureExtractor:
    def __init__(self):
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        print(f"Using device: {self.device}")
        
        # Load pre-trained ResNet50
        self.model = models.resnet50(pretrained=True)
        # Remove the final classification layer
        self.model = torch.nn.Sequential(*(list(self.model.children())[:-1]))
        self.model = self.model.to(self.device)
        self.model.eval()
        
        # Image preprocessing pipeline
        self.transform = transforms.Compose([
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ])
    
    def extract_features(self, image):
        """Extract features from PIL Image or file path"""
        try:
            if isinstance(image, str):
                # If it's a file path
                image = Image.open(image).convert('RGB')
            elif isinstance(image, Image.Image):
                # If it's already a PIL Image
                image = image.convert('RGB')
            else:
                raise ValueError("Input must be file path or PIL Image")
            
            # Apply transformations and add batch dimension
            image = self.transform(image).unsqueeze(0)
            image = image.to(self.device)
            
            # Extract features
            with torch.no_grad():
                features = self.model(image)
            
            # Flatten and return as numpy array
            return features.squeeze().cpu().numpy().flatten()
            
        except Exception as e:
            print(f"Error extracting features: {e}")
            return None