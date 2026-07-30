import gymnasium as gym
from gymnasium import spaces
import numpy as np
import matplotlib.pyplot as plt
import random

class TankEnv(gym.Env):
    def __init__(self, render_mode=None):
        super().__init__()
        self.size = 10  # Размер поля 10x10
        self.render_mode = render_mode
        
        # Действия: 0: Вперед, 1: Назад, 2: Поворот влево, 3: Поворот вправо
        self.action_space = spaces.Discrete(4)
        
        # Состояние: (x, y, angle_idx)
        # x, y - от 0 до 9, angle_idx - 0: Северо, 1: Восток, 2: Юг, 3: Запад
        self.observation_space = spaces.MultiDiscrete([self.size, self.size, 4])
        
        self.obstacles = [[3,3], [3,4], [3,5], [7,7], [7,6]]
        self.target_pos = np.array([9, 9])

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        # Рандомная начальная позиция (не в препятствии и не в цели)
        self.tank_pos = np.array([0, 0])
        self.tank_angle = 0 # Смотрит вверх (Север)
        return self._get_obs(), {}

    def _get_obs(self):
        return np.array([self.tank_pos[0], self.tank_pos[1], self.tank_angle], dtype=np.int32)

    def step(self, action):
        prev_dist = np.linalg.norm(self.tank_pos - self.target_pos)
        
        # 1. Логика поворотов
        if action == 2: # Влево
            self.tank_angle = (self.tank_angle - 1) % 4
        elif action == 3: # Вправо
            self.tank_angle = (self.tank_angle + 1) % 4
            
        # 2. Логика движения (Вперед/Назад)
        move = 0
        if action == 0: move = 1  # Вперед
        elif action == 1: move = -1 # Назад
        
        if move != 0:
            direction_vectors = [[0, -1], [1, 0], [0, 1], [-1, 0]] # С, В, Ю, З
            vec = np.array(direction_vectors[self.tank_angle]) * move
            new_pos = self.tank_pos + vec
            
            # Проверка границ и препятствий
            if (0 <= new_pos[0] < self.size and 0 <= new_pos[1] < self.size 
                and list(new_pos) not in self.obstacles):
                self.tank_pos = new_pos
                collision = False
            else:
                collision = True
        else:
            collision = False

        # 3. Награды
        curr_dist = np.linalg.norm(self.tank_pos - self.target_pos)
        terminated = False
        reward = -1 # Штраф за время
        
        if np.array_equal(self.tank_pos, self.target_pos):
            reward = 100
            terminated = True
        elif collision:
            reward = -10
        else:
            reward += 10 if curr_dist < prev_dist else -5

        return self._get_obs(), reward, terminated, False, {}

# --- Обучение Агента (Задание №3) ---

env = TankEnv()
# Q-таблица: [x, y, angle, action] -> 10x10x4x4
q_table = np.zeros((10, 10, 4, 4))

alpha = 0.1
gamma = 0.95
epsilon = 1.0
epsilon_decay = 0.999
min_epsilon = 0.05
episodes = 5000

rewards_history = []

for ep in range(episodes):
    state, _ = env.reset()
    total_reward = 0
    done = False
    
    while not done:
        # Эпсилон-жадная стратегия
        if random.random() < epsilon:
            action = env.action_space.sample()
        else:
            action = np.argmax(q_table[state[0], state[1], state[2]])
            
        next_state, reward, done, _, _ = env.step(action)
        
        # Q-Learning Update
        old_value = q_table[state[0], state[1], state[2], action]
        next_max = np.max(q_table[next_state[0], next_state[1], next_state[2]])
        
        q_table[state[0], state[1], state[2], action] = (1 - alpha) * old_value + alpha * (reward + gamma * next_max)
        
        state = next_state
        total_reward += reward
    
    epsilon = max(min_epsilon, epsilon * epsilon_decay)
    rewards_history.append(total_reward)

# --- Визуализация и Тесты (Задание №4) ---

plt.plot(rewards_history)
plt.title("Progress")
plt.xlabel("Episode")
plt.ylabel("Reward")
plt.show()

# Тестовый запуск
state, _ = env.reset()
print("Путь танка:")
for _ in range(20):
    action = np.argmax(q_table[state[0], state[1], state[2]])
    state, r, done, _, _ = env.step(action)
    print(f"Позиция: {state[:2]}, Угол: {state[2]}")
    if done: break
