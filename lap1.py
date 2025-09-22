import gymnasium as gym

# Create environment
env = gym.make("CartPole-v1", render_mode="human")

# Reset environment
obs, info = env.reset()

for _ in range(500):
    action = env.action_space.sample()   # random action
    obs, reward, done, truncated, info = env.step(action)
    if done or truncated:
        obs, info = env.reset()

env.close()