# RL Learning

A persistent workspace for learning Reinforcement Learning, following Sutton & Barto
plus OpenAI Spinning Up, building toward PPO and RLHF/DPO/CAI.

## How to use

Open this repo in **GitHub Codespaces** (green `Code` button → Codespaces → Create).
The dev container automatically installs everything in `requirements.txt`, so the
environment is ready to code in within a minute or two.

**Important habit:** after every working session, run `git add . && git commit -m "..." && git push`.
The Codespace can be deleted if left idle for too long, but anything pushed to GitHub is safe.
Stop the Codespace (don't just close the tab) when done to avoid burning free core-hours.

## Structure

```
rl-learning/
├── .devcontainer/
│   └── devcontainer.json    # auto-setup for Codespaces
├── requirements.txt         # RL libraries
├── notebooks/               # exploration, plotting, experiments
├── ppo/                     # PPO implementations (from-scratch + CleanRL reference)
└── notes/                   # markdown notes per chapter / concept
```

## Roadmap (6 weeks)

- **Week 1-2:** RL fundamentals — Sutton ch. 1-6 + Spinning Up Part 1-3
- **Week 3-4:** PPO — paper (Schulman 2017) + CleanRL + from-scratch on CartPole/LunarLander
- **Week 5-6:** RLHF / DPO / CAI — InstructGPT, DPO, Constitutional AI + DPO fine-tune with `trl`

## Quick sanity check

After the container builds, run `python check_env.py` to confirm Gymnasium works.
