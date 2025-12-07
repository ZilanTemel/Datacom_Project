# Data Communication Error Detection Project

This project simulates various error detection techniques in data transmission.

## Components

- `client1_sender.py`: Sends data with an error check code.
- `server_corruptor.py`: Intercepts and randomly corrupts the data.
- `client2_receiver.py`: Receives data and checks integrity.
- `checks.py`: Contains error checking methods (PARITY, CRC, etc.).
- `corruptions.py`: Contains random corruption methods.

## Usage

```bash
# Receiver
python client2_receiver.py --host 127.0.0.1 --port 9002

# Server/Corruptor
python server_corruptor.py --listen-host 127.0.0.1 --listen-port 9001 --forward-host 127.0.0.1 --forward-port 9002 --error-rate 0.5

# Sender
python client1_sender.py --server-host 127.0.0.1 --server-port 9001 --method PARITY
