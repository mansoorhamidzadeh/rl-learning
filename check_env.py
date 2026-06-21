"""
Quick sanity check that Gymnasium and the RL stack are working.
Run this once after the Codespace builds:  python check_env.py
"""

import gymnasium as gym
import numpy as np
import torch


def main() -> None:
    print(f"NumPy {np.__version__}")
    print(f"PyTorch {torch.__version__}  (CUDA available: {torch.cuda.is_available()})")

    env = gym.make("CartPole-v1")
    obs, info = env.reset(seed=0)
    print(f"\nCartPole-v1 loaded.")
    print(f"  observation space: {env.observation_space}")
    print(f"  action space:      {env.action_space}")

    # take 5 random steps just to confirm the loop runs
    total_reward = 0.0
    for _ in range(5):
        action = env.action_space.sample()
        obs, reward, terminated, truncated, info = env.step(action)
        total_reward += reward
        if terminated or truncated:
            obs, info = env.reset()
    env.close()

    print(f"  ran 5 random steps, reward collected: {total_reward}")
    print("\nEnvironment is ready. Start with notes/ or ppo/ when you're set.")


if __name__ == "__main__":
    main()
