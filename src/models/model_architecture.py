import torch
import torch.nn as nn
import torch.nn.functional as F
import pytorch_lightning as pl
from torchvision.models import mobilenet_v2
from torchmetrics import Accuracy, F1Score

class DrowsinessModel(pl.LightningModule):
    def __init__(self, num_classes=2, l_r=1e-4):
        super().__init__()
        self.save_hyperparameters()

        # Backbone MobileNetV2 adapté pour images en niveaux de gris (1 canal)
        backbone = mobilenet_v2(pretrained=True)
        # Remplacer la première couche pour 1 canal
        first_conv = backbone.features[0][0]
        backbone.features[0][0] = nn.Conv2d(1, first_conv.out_channels, kernel_size=first_conv.kernel_size,
                                            stride=first_conv.stride, padding=first_conv.padding, bias=first_conv.bias is not None)
        self.feature_extractor = backbone.features
        self.pool = nn.AdaptiveAvgPool2d((1, 1))
        self.dropout = nn.Dropout(0.3)
        self.classifier = nn.Linear(backbone.last_channel, num_classes)

        # Métriques
        self.acc = Accuracy(task="multiclass", num_classes=num_classes)
        self.f1 = F1Score(task="multiclass", num_classes=num_classes)

    def forward(self, x):
        # S'assurer que l'entrée a bien 1 canal
        if x.shape[1] != 1:
            x = x.mean(dim=1, keepdim=True)
        x = self.feature_extractor(x)
        x = self.pool(x)
        x = x.view(x.size(0), -1)
        x = self.dropout(x)
        return self.classifier(x)

    def training_step(self, batch, batch_idx):
        x, y = batch
        logits = self(x)
        loss = F.cross_entropy(logits, y)
        self.log("train_loss", loss)
        return loss

    def validation_step(self, batch, batch_idx):
        x, y = batch
        logits = self(x)
        loss = F.cross_entropy(logits, y)
        preds = logits.argmax(dim=1)
        acc = self.acc(preds, y)
        f1 = self.f1(preds, y)
        self.log("val_loss", loss, prog_bar=True)
        self.log("val_acc", acc, prog_bar=True)
        self.log("val_f1", f1, prog_bar=True)

    def configure_optimizers(self):
        optimizer = torch.optim.AdamW(self.parameters(), lr=self.hparams.l_r)
        scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=10)
        return {"optimizer": optimizer, "lr_scheduler": scheduler}

