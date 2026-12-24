# Step Judge

A small simulation of one question in agent evaluation: if you estimate how good things look after each step by restarting from there many times, how often do you flag the step that really mattered, and how often do you flag one that did not?

The toy episode has four steps. Each is good with probability 0.7, and the run succeeds only if step 2 is good. A step is flagged when the estimated value moves by 0.2 or more. The program prints measured flag rates beside exact ones for n = 10, 20, 50, 100 and 200 continuations.

## Limits

This says nothing about real agents. Steps are independent dice rolls, there is one decisive step, and the 0.2 threshold is a choice made for this exercise. The paper calls a step decisive when the confidence interval of its advantage excludes zero, which this program does not do.

## Setup and use

Python 3.12 or later, standard library only. No secrets or settings.

    python main.py
    python -m unittest -v

## Release build (Windows)

Download the [Step-Judge.exe](https://github.com/polarvapourer/Step-Judge/releases/download/v1.0.0/Step-Judge.exe), see the [latest release](https://github.com/polarvapourer/Step-Judge/releases/latest), or build it:

    python -m venv .venv
    .venv\Scripts\python -m pip install pyinstaller==6.22.3
    .venv\Scripts\pyinstaller --onefile --name Step-Judge --icon assets/step-judge.ico --add-data "assets/step-judge.ico;assets" main.py

The result is in `dist\`. It is not code-signed, so Windows SmartScreen may warn.

## References

Glass, M., Shankar, S., Gaetano, R., Srinivas, K. and Katz, M. (2026). Counterfactual ground truth for credit assignment in agent trajectories. arXiv. Available at: https://arxiv.org/abs/2612.35807v1 [Accessed 24 Dec. 2026].

## License

MIT. See the [LICENSE](https://github.com/polarvapourer/Step-Judge/blob/main/LICENSE).