import gym_tetris
import gymnasium as gym

env = gym.make("TetrisA-v0", render_mode="human")

state, info = env.reset()
done = False

while not done:
    action = env.action_space.sample()  # hành động ngẫu nhiên
    state, reward, terminated, truncated, info = env.step(action) 
    done = terminated or truncated

env.close()
