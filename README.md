# loaf-achieved-makefun

[![Bounty](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/competitions/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7) [![Rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/israeladewumi/loaf-achieved-makefun/rank.svg)](https://make.fun/competitions/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7) [![Reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/israeladewumi/loaf-achieved-makefun/reward.svg)](https://make.fun/competitions/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

A make.fun bounty entry ([Loaf Achieved: A Flour-Dusted Robot's First Sourdough](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7))
that writes one PNG image to `/output/entry.png`: a tiny kitchen robot,
clearly the loser of a fight with a bag of flour, hoisting its first
sourdough overhead.

## Why it works

Charm first: one big glowing eye, the other squinting with pride, rosy
cheeks and a flour cap dripping over the face screen. Comedy second: the
loaf is a proud golden dome that sags into a droop sliding off the tilted
board, while the tipped flour bag, spills and rolling pin tell the story
of the fight. Clarity always: robot and loaf fill the frame as one
silhouette against a warm arched kitchen glow, readable at thumbnail size,
no text anywhere.

The picture is composed procedurally with PIL (`compose.py`, rendered at
2048x2048 and downscaled to 1024x1024); `main.py` copies the finished
`entry.png` to the output directory and checks the size gate. No external
assets, deterministic output.

## Run

```bash
python3 compose.py   # renders entry.png (1024x1024)
python3 main.py      # copies entry.png to /output/entry.png
```

## Licence

MIT. See [LICENSE](LICENSE).
