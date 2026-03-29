import random
import argparse
import time

random.seed(0)


class Die:
    def roll(self):
        return random.randint(1, 6)


class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0

    def get_move(self, turn_total):
        pass


class HumanPlayer(Player):
    def get_move(self, turn_total):
        move = input("Enter r to roll or h to hold: ").lower()

        while move != "r" and move != "h":
            move = input("Invalid input. Enter r to roll or h to hold: ").lower()

        return move


class ComputerPlayer(Player):
    def get_move(self, turn_total):
        hold_at = min(25, 100 - self.score)

        if turn_total >= hold_at:
            print(self.name + " chooses h")
            return "h"
        else:
            print(self.name + " chooses r")
            return "r"


class PlayerFactory:
    def create_player(self, player_type, name):
        if player_type == "human":
            return HumanPlayer(name)
        elif player_type == "computer":
            return ComputerPlayer(name)


class PigGame:
    def __init__(self, player1_type, player2_type):
        self.die = Die()
        factory = PlayerFactory()
        self.players = [
            factory.create_player(player1_type, "Player 1"),
            factory.create_player(player2_type, "Player 2")
        ]
        self.current_player = 0

    def play_turn(self):
        player = self.players[self.current_player]
        turn_total = 0
        last_roll = "-"

        print("\n" + player.name + "'s turn")

        while True:
            print("Roll:", last_roll)
            print("Turn total:", turn_total)
            print("Score:", player.score)

            move = player.get_move(turn_total)

            if move == "r":
                roll = self.die.roll()
                last_roll = roll
                print(player.name + " rolled " + str(roll))

                if roll == 1:
                    print("Turn over")
                    turn_total = 0
                    break
                else:
                    turn_total = turn_total + roll

            elif move == "h":
                player.score = player.score + turn_total
                print(player.name + " holds")
                print(player.name + " score is now " + str(player.score))
                break

        if self.current_player == 0:
            self.current_player = 1
        else:
            self.current_player = 0

    def play_game(self):
        print("Welcome to Pig")

        while True:
            if self.players[0].score >= 100 or self.players[1].score >= 100:
                break

            self.play_turn()

        if self.players[0].score > self.players[1].score:
            print("\nPlayer 1 wins")
        elif self.players[1].score > self.players[0].score:
            print("\nPlayer 2 wins")
        else:
            print("\nTie game")


class TimedGameProxy:
    def __init__(self, game):
        self.game = game
        self.start_time = time.time()

    def play_game(self):
        print("Timed Pig")
        print("Game ends at 100 points or after 1 minute")

        while True:
            if self.game.players[0].score >= 100 or self.game.players[1].score >= 100:
                break

            if time.time() - self.start_time >= 60:
                print("\nTime is up")
                break

            self.game.play_turn()

        if self.game.players[0].score > self.game.players[1].score:
            print("\nPlayer 1 wins")
        elif self.game.players[1].score > self.game.players[0].score:
            print("\nPlayer 2 wins")
        else:
            print("\nTie game")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--player1", choices=["human", "computer"], required=True)
    parser.add_argument("--player2", choices=["human", "computer"], required=True)
    parser.add_argument("--timed", action="store_true")

    args = parser.parse_args()

    game = PigGame(args.player1, args.player2)

    if args.timed:
        timed_game = TimedGameProxy(game)
        timed_game.play_game()
    else:
        game.play_game()


if __name__ == "__main__":
    main()