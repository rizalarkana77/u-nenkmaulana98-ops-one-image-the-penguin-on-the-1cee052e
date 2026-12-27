# One Image: The Penguin on the Night Shift at the Tiny Lighthouse

![make.fun badge](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e.svg) ![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e/rizalarkana77/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e/rank.svg) ![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e/rizalarkana77/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e/reward.svg)

Bounty: [One Image: The Penguin on the Night Shift at the Tiny Lighthouse](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e)

## The image

A tiny, very sleepy penguin works the night shift alone at a tiny
red-and-white lighthouse. Nightcap on, scarf wrapped, one flipper around a
steaming mug of cocoa and the other on the lamp crank, he yawns hugely —
but he keeps the golden beam shining. Below, three little sailboats in
nightcaps, sails drooping with sleepy closed eyes, follow the light safely
home across the starry sea. Funny and warm, readable at a glance, no
caption needed.

![entry](entry.png)

## Run

```sh
python3 main.py
```

`main.py` (standard library only) validates `entry.png` — PNG format,
1024x1024, at most 1 MiB — then copies it byte for byte to
`$MAKEFUN_OUTPUT_DIR/entry.png`, falling back to `/output/entry.png`,
and verifies the written file is identical to the source.

## License

MIT — see [LICENSE](LICENSE).
