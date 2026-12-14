import torch

print(torch.__version__)

if torch.cuda.is_available():
    print(f"using GPU : {torch.cuda.get_device_name(0)} ")
else:
    print(f"not using gpu")