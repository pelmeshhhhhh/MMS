import random
import numpy as np
import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

W = ( (3, 0), (5, 1) )

ROUNDS = 200
SIMULATIONS = 100

class Strategy:
    def __dir__(self, name, is_stochastic = False):
        self.name = name
        self.is_stochastic = is_stochastic

    def reset(self):
        pass

    def get_action(self, my_hist, opp_hist):
        raise NotImplementedError


class Alex(Strategy):
    def __init__(self):
        self.name = 'Alex'
        self.is_stochastic = True

    def get_action(self, my_hist, opp_hist):
        return 1

class Bob(Strategy):
    def __init__(self):
        self.name = 'Bob'
        self.is_stochastic = True

    def get_action(self, my_hist, opp_hist):
        return 0

class Clara(Strategy):
    def __init__(self):
        self.name = 'Clara'
        self.is_stochastic = True

    def get_action(self, my_hist, opp_hist):
        return opp_hist[-1] if opp_hist else 0

class Denis(Strategy):
        def __init__(self):
            self.name = 'Denis'
            self.is_stochastic = True

        def get_action(self, my_hist, opp_hist):
            return 1 - opp_hist[-1] if opp_hist else 0

class Emma(Strategy):
    def __init__(self):
        self.name = 'Emma'
        self.is_stochastic = True

    def get_action(self, my_hist, opp_hist):
        return 1 if ((len(opp_hist) + 1)% 20) == 0 else 0

class Frida(Strategy):
    def __init__(self):
        self.name = 'Frida'
        self.is_stochastic = True

    def get_action(self, my_hist, opp_hist):
        return 1 if 1 in opp_hist else 0

class George(Strategy):
    def __init__(self):
        self.name = 'George'
        self.is_stochastic = True

    def get_action(self, my_hist, opp_hist):
        if len(opp_hist) <= 2: return 0
        return 1 if opp_hist[-1] == 1 and opp_hist[-2] == 1 else 0

class Hank(Strategy):
    def __init__(self):
        self.name = 'Hank'
        self.is_stochastic = True

    def get_action(self, my_hist, opp_hist):
        return random.choice([0, 1])

class Ivan(Strategy):
    def __init__(self):
        self.name = 'Ivan'
        self.is_stochastic = True

    def get_action(self, my_hist, opp_hist):
        return 0 if random.random() < 0.9 else 1

class Jack(Strategy):
    def __init__(self):
        self.name = 'Jack'
        self.is_stochastic = True

    def get_action(self, my_hist, opp_hist):
        if not opp_hist: return 0
        return 1 if opp_hist[-1] == 1 & (random.random() < 0.25) else 0

class Kevin(Strategy):
    def __init__(self):
        self.name = 'Kevin'
        self.is_stochastic = True

    def get_action(self, my_hist, opp_hist):
        if not opp_hist: return 0
        action = opp_hist[-1]
        return 1 - action if random.random() < 0.25 else action

class Lucas(Strategy):
    def __init__(self):
        self.name = 'Lucas'
        self.is_stochastic = True

    def reset(self):
        self.k = random.randint(1, 50)

    def get_action(self, my_hist, opp_hist):
        turn = len(my_hist) + 1
        return 1 if turn % self.k == 0 else 0


class Max(Strategy):
    def __init__(self):
        self.name = 'Max'
        self.is_stochastic = True

    def reset(self):
        self.phase = 0
        self.remaining = random.randint(0, 20)

    def get_action(self, my_hist, opp_hist):
        while self.remaining == 0:
            self.phase = 1 - self.phase
            self.remaining = random.randint(0, 20)
        self.remaining -= 1
        return self.phase

class Natan(Strategy):
    def __init__(self):
        self.name = 'Natan'
        self.is_stochastic = True

    def get_action(self, my_hist, opp_hist):
        if not opp_hist: return 0
        defect_rate = sum(opp_hist) / len(opp_hist)
        return 1 if random.random() < defect_rate else 0


def play_match(strat_a, strat_b, rounds=ROUNDS):
    strat_a.reset()
    strat_b.reset()
    hist_a, hist_b = [], []
    score_a = 0
    streak_a, max_streak_a = 0, 0

    for _ in range(rounds):
        action_a = strat_a.get_action(hist_a, hist_b)
        action_b = strat_b.get_action(hist_b, hist_a)

        hist_a.append(action_a)
        hist_b.append(action_b)

        wa = W[action_a][action_b]
        wb = W[action_b][action_a]
        score_a += wa

        if wa == 5 and wb == 0:
            streak_a += 1
            if streak_a > max_streak_a:
                max_streak_a = streak_a
        else:
            streak_a = 0

    return score_a, max_streak_a


def run_tournaments():
    det_strats = [Alex(), Bob(), Clara(), Denis(), Emma(), Frida(), George()]
    stoch_strats = [Hank(), Ivan(), Jack(), Kevin(), Lucas(), Max(), Natan()]
    all_strats = det_strats + stoch_strats

    det_names = [s.name for s in det_strats]
    df_det_scores = pd.DataFrame(index=det_names, columns=det_names)
    df_det_streaks = pd.DataFrame(index=det_names, columns=det_names)

    for s1 in det_strats:
        for s2 in det_strats:
            score, streak = play_match(s1, s2)
            df_det_scores.loc[s1.name, s2.name] = score
            df_det_streaks.loc[s1.name, s2.name] = streak

    print("Детерминированные стратегии\n")
    print("Общее число очков")
    print(df_det_scores, "\n")

    print("Длина наибольшей доминирующей серии")
    print(df_det_streaks, "\n")

    all_names = [s.name for s in all_strats]
    df_mean = pd.DataFrame(index=all_names, columns=all_names, dtype=float)
    df_median = pd.DataFrame(index=all_names, columns=all_names, dtype=float)
    df_var = pd.DataFrame(index=all_names, columns=all_names, dtype=float)

    for s1 in all_strats:
        for s2 in all_strats:
            sims = 1 if not s1.is_stochastic and not s2.is_stochastic else SIMULATIONS
            scores = []
            for _ in range(sims):
                score, _ = play_match(s1, s2)
                scores.append(score)

            df_mean.loc[s1.name, s2.name] = np.mean(scores)
            df_median.loc[s1.name, s2.name] = np.median(scores)
            df_var.loc[s1.name, s2.name] = np.var(scores)

    print("Все стратегии\n")

    print(f"Среднее число очков (Все против всех, {SIMULATIONS} симуляций")
    print(df_mean.round(2), "\n")

    print("Медианное число очков")
    print(df_median, "\n")

    print("Дисперсия числа очков")
    print(df_var.round(2), "\n")


if __name__ == "__main__":
    run_tournaments()