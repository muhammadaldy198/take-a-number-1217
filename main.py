"""One calm line for the 3 A.M. outage status page.

Mechanism: a queue receipt. The exact minute and the exact retry
count prove a real incident is being watched, balances-safe keeps
the reader steady before any joke lands, and the retry storm --
the thing every outage page dreads -- is recast as a polite queue
the reader must take a number behind. That reversal only works on
an outage status page, so the line cannot move to a sibling
bounty unchanged. No fix is claimed: payments are down, the queue
is real, and the punch is the last clause. The reader is never
told to retry, which would feed the very storm being joked about.
"""

import os

LINE = (
    "3:09 a.m. status: payments down, balances safe; 41,208 retries "
    "are queueing politely, so please take a number behind them."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
