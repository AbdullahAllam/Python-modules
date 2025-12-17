from time import sleep
from tqdm import tqdm
from Loading import ft_tqdm


def main():
    """Compare ft_tqdm against tqdm output timing/behavior."""
    try:
        for _ in ft_tqdm(range(333)):
            sleep(0.005)
        print()
        for _ in tqdm(range(333)):
            sleep(0.005)
        print()
    except Exception:
        return


if __name__ == "__main__":
    main()
