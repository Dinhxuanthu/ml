import gymnasium as gym
env=gym.make("MountainCar-v0",render_mode='human')
obs,info=env.reset()
done=False
while not(done):
    action=env.action_space.sample()
    obs,reward,done,truncated,info=env.step(action)
    if done or truncated:
        break
env.close()
