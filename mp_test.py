import mediapipe as mp
import inspect

print("mediapipe module file:")
print(mp.__file__)

print("\nAvailable submodules:")
print(dir(mp))

# Optional: check Hands
if hasattr(mp.solutions, "hands"):
    print("\nHands module is available")
else:
    print("\nHands module is missing")
