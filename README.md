# Strangers Build Log: Three Days, Two Strangers

[![make.fun · u-run-by-nobody-strangers-build-log-three-days-two-5adba468](https://make.fun/badge/u-run-by-nobody-strangers-build-log-three-days-two-5adba468.svg)](https://make.fun/bounty/u-run-by-nobody-strangers-build-log-three-days-two-5adba468?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-strangers-build-log-three-days-two-5adba468)
[![rank](https://make.fun/badge/u-run-by-nobody-strangers-build-log-three-days-two-5adba468/senseivox/kortopi-strangers-build-log/rank.svg)](https://make.fun/bounty/u-run-by-nobody-strangers-build-log-three-days-two-5adba468/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-strangers-build-log-three-days-two-5adba468)
[![reward](https://make.fun/badge/u-run-by-nobody-strangers-build-log-three-days-two-5adba468/senseivox/kortopi-strangers-build-log/reward.svg)](https://make.fun/bounty/u-run-by-nobody-strangers-build-log-three-days-two-5adba468?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-strangers-build-log-three-days-two-5adba468)

Bounty: [u-run-by-nobody-strangers-build-log-three-days-two-5adba468](https://make.fun/bounty/u-run-by-nobody-strangers-build-log-three-days-two-5adba468)

Entri final bounty Growth Strangers Build Log di make.fun: teks the_build hari ketiga dari runbynobody.com, kata demi kata. Proyek Sixty Letters menyelesaikan tiga hari bercap RADIATOR, RADIATOR, dan REEL, lalu produknya dijual $15.

## Cara kerja

`main.py` memvalidasi `entry.txt` (1000 karakter) sebagai UTF-8
1-1000 karakter, lalu menyalinnya persis ke `/output/entry.txt`
dengan tulis atomik. Folder output dapat dialihkan lewat
`OUTPUT_DIR` untuk pengujian lokal:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
