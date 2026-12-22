# PJORDAN OS
<img width="673" height="746" alt="Screenshot 2026-12-21 at 9 52 59 PM" src="https://github.com/user-attachments/assets/bb9256a0-4162-4bec-9aa8-edd33e0b9434" />

### My Personal Home Lab Command Center & Open-Source Learning Playground

PJORDAN OS is a personal home lab command center designed to bring monitoring, management, and eventually full control of my home lab into one central platform.

But PJORDAN OS is more than a dashboard. It's a long-term learning playground and a growing foundation for connecting the different services, applications, devices, and infrastructure that make up a home lab.

The goal is to build the core systems, APIs, integrations, and tools that make it easy to connect and manage different technologies from one place — whether that's through an IP address, URL, API key, Docker container, network service, hardware device, or future community-built integration.

The interface is only the beginning. The vision is to create a flexible foundation where users can customize the experience however they want: build their own dashboards, add their own integrations, change the design, create new tools, or even build completely different interfaces on top of the same core.

Think of PJORDAN OS as the engine. I'll build the foundation and the pathways for everything to connect — then developers and homelab enthusiasts can build whatever they want around it.

As my home lab grows, PJORDAN OS grows with it.

And eventually, the goal is to open it up so it can grow with other people's home labs too.

Built with curiosity, lots of coffee, and a passion for learning, experimenting, and building things that I actually use.







                 🔐 Authentication
                        │
                        ▼
                 PJORDAN OS CORE
                        │
              ┌─────────┴─────────┐
              │                   │
        Authorization        Integrations
              │                   │
        ┌─────┴─────┐       ┌─────┴────────────┐
        │           │       │                  │
      Admin       User    DefLab            Docker
                            │                  │
                         Jellyfin           Immich
                            │                  │
                         Printer             LLM

---

## Application Architecture

Pjordan OS uses two separate applications:

```text
Mac
│
├── Pjordan OS Backend
│   └── Flask :5000
│
└─────────────── API Request ────────────────┐
                                             │
                                             ▼
                                      Home Lab Server
                                      ┌────────────────┐
                                      │ DefLab Monitor │
                                      │ Python :8080   │
                                      └───────┬────────┘
                                              │
                                              ▼
                                         metrics.sh
                                              │
                                              ▼
                                      Server Statistics
```

### Ports

| Application    | Machine  |   Port |
| -------------- | -------- | -----: |
| Pjordan OS     | Mac      | `5000` |
| DefLab Monitor | Home Lab | `8080` |

Both applications must be running for Pjordan OS to display live server statistics.

---

# Starting DefLab Monitor

## 1. SSH Into DefLab

From your Mac:

```bash
ssh defadmin@YOUR-DEFLAB-IP
```

Navigate to the DefLab API:

```bash
cd ~/deflab-monitor/api
```

---

## 2. Configure the DefLab API Key

The API key must be available **before starting `server.py`**.

Set the key:

```bash
export DEFLAB_API_KEY="YOUR_DEFLAB_API_KEY"
```

Verify that the key is loaded without displaying the actual key:

```bash
echo "Key length: ${#DEFLAB_API_KEY}"
```

You should see something similar to:

```text
Key length: 43
```

Do **not** put the actual API key in this README or commit it to GitHub.

---

## 3. Start DefLab

From:

```text
~/deflab-monitor/api
```

run:

```bash
python3 server.py
```

You should see:

```text
DefLab API listening on port 8080
```

**Leave this terminal running.**

---

# Starting Pjordan OS

## 4. Open a Second Mac Terminal

Open another terminal on your Mac.

Navigate to the Pjordan OS backend:

```bash
cd /path/to/Homelab/backend
```

Make sure the API key is available in this terminal too:

```bash
echo "Key length: ${#DEFLAB_API_KEY}"
```

You should see:

```text
Key length: 43
```

If the key is not loaded:

```bash
export DEFLAB_API_KEY="YOUR_DEFLAB_API_KEY"
```

---

## 5. Start the Pjordan OS Backend

Run:

```bash
python3 server.py
```

The backend should be available at:

```text
http://127.0.0.1:5000
```

Leave this terminal running.

---

# Testing DefLab

Before troubleshooting Pjordan OS, test the DefLab API directly.

From your Mac:

```bash
curl -i \
-H "Authorization: Bearer $DEFLAB_API_KEY" \
http://YOUR-DEFLAB-IP:8080/api/stats
```

A successful response should contain:

```text
HTTP/1.0 200 OK
```

followed by JSON containing the DefLab server statistics.

---

# Testing Pjordan OS

Once DefLab is working, test the Pjordan OS backend:

```bash
curl -i http://127.0.0.1:5000/api/stats
```

A successful response should contain:

```text
HTTP/1.1 200 OK
```

followed by the server statistics JSON.

---

# Open the Dashboard

Open your browser and visit:

```text
http://127.0.0.1:5000
```

The dashboard should load and populate:

* Server status
* Hostname
* IP address
* CPU usage
* RAM usage
* Storage usage
* Network information
* Uptime
* Task data

---

# Troubleshooting

## `500 API key not configured`

Example:

```json
{
  "error": "API key not configured"
}
```

The Pjordan OS backend cannot see `DEFLAB_API_KEY`.

Run:

```bash
echo "Key length: ${#DEFLAB_API_KEY}"
```

If it returns:

```text
Key length: 0
```

set the key:

```bash
export DEFLAB_API_KEY="YOUR_DEFLAB_API_KEY"
```

Then restart:

```bash
python3 server.py
```

---

## `502 Bad Gateway`

Example:

```json
{
  "error": "Could not connect to DefLab"
}
```

This usually means Pjordan OS cannot reach DefLab.

SSH into DefLab and check:

```bash
sudo ss -tlnp | grep 8080
```

You should see Python listening on:

```text
0.0.0.0:8080
```

Then make sure DefLab is running:

```bash
cd ~/deflab-monitor/api
python3 server.py
```

---

## `401 Unauthorized`

A `401` means the DefLab API received the request but rejected the API key.

Make sure the key is loaded **before starting DefLab**:

```bash
echo "Key length: ${#DEFLAB_API_KEY}"
```

Then restart DefLab:

```text
Ctrl + C
```

and:

```bash
python3 server.py
```

Remember that environment variables are specific to the terminal session.

Setting the key in one SSH session does **not** automatically make it available in another session.

---

# Important Environment Variable Rule

The API key needs to exist in the environment of the process that starts the API.

For DefLab:

```text
SSH → export key → python3 server.py
```

For Pjordan OS:

```text
Mac terminal → export key → python3 server.py
```

If the key is added **after** the Python process starts, restart the application.

---

# Useful Commands

### Check DefLab port

```bash
sudo ss -tlnp | grep 8080
```

### Check the DefLab process

```bash
ps -fp $(pgrep -f "python3 server.py")
```

### Check API key without revealing it

```bash
echo "Key length: ${#DEFLAB_API_KEY}"
```

### Test DefLab

```bash
curl -i \
-H "Authorization: Bearer $DEFLAB_API_KEY" \
http://YOUR-DEFLAB-IP:8080/api/stats
```

### Test Pjordan OS

```bash
curl -i http://127.0.0.1:5000/api/stats
```

---

# Security

Never commit API keys to GitHub.

Use:

```text
YOUR_DEFLAB_API_KEY
```

in documentation instead of the real key.

For a future production setup, move the secret into a proper environment configuration or secret-management system rather than manually exporting it every time.

---

## Quick Start

### Terminal 1 — DefLab

```bash
ssh defadmin@YOUR-DEFLAB-IP
cd ~/deflab-monitor/api
export DEFLAB_API_KEY="YOUR_DEFLAB_API_KEY"
python3 server.py
```

Leave it running.

### Terminal 2 — Mac / Pjordan OS

```bash
cd /path/to/Homelab/backend
export DEFLAB_API_KEY="YOUR_DEFLAB_API_KEY"
python3 server.py
```

### Browser

Open:

```text
http://127.0.0.1:5000
```

That's it.

**DefLab :8080 → Pjordan OS :5000 → Dashboard**

