#!/usr/bin/env -S uv run --script

# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "numpy",
#     "torch",
# ]
# ///

import torch
import torch.nn as nn
import numpy as np

class Model(nn.Module):
    def __init__(self):
        super(Model, self).__init__()

    def forward(self, x):
        return shape(x)

def main():
    a = torch.from_numpy(np.arange(0, 6).reshape(2, 3))
    b = torch.from_numpy(np.arange(6, 12).reshape(2, 3))
    index = torch.from_numpy(np.array([[2, 1, 0],[2,1,0]]))
    dim = 0
    c = torch.scatter(a, 0, index, b)

if __name__ == "__main__":
    main()
