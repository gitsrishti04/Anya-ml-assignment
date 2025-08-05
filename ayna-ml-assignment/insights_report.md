# Insights Report

## Problem
Coloring polygons in images based on color names.

## Model
UNet architecture.

## Training Observations
- Dice loss decreased significantly over epochs.
- Overfitting started after ~15 epochs.
- Data augmentations were helpful.

## Results
- Validation Dice Score: 0.7
- Visualizations in inference notebook.

## Challenges
- Limited dataset size.
- Need for more augmentations.

## Future Work
- Try deeper encoder (ResNet34).
- Use larger datasets.
