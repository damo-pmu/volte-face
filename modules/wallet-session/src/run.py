# Local runner: prints simulated wallet connect/disconnect events.
# Run from the module folder: python src/run.py
# All events are labeled as simulation only; no real wallet connection.

import sys
from session import WalletSessionSimulator


def main():
    sim = WalletSessionSimulator()

    c = sim.simulate_connect(address="0x1111111111111111111111111111111111111111")
    print(f'SIMULATED WALLET CONNECT: address={c["address"]} status={c["status"]} labeled_as={c["labeled_as"]}')
    print('  session_id:', c["session_id"])

    d = sim.simulate_disconnect(c["session_id"])
    print(f'SIMULATED WALLET DISCONNECT: session_id={d["session_id"]} status={d["status"]}')

    sessions = sim.list_sessions()
    print('ACTIVE SESSIONS:', len(sessions))

    print('WALLET SESSION OK')


if __name__ == '__main__':
    sys.exit(main())