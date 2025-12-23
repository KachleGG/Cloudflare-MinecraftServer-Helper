# Cloudflare-MinecraftServer-Helper

An easy client-side tool for people connecting to Minecraft servers that are forwarded through Cloudflare tunnels.

## Setup

1. Run the Minecraft server on your actuall server

2. Setup a TCP tunnel to your server and input the right port for it

3. Than every client that wants to connect to that server has to have this utility and run the run.py program - the usage is below

## Usage

1. Run the application:
   - click on run.py it or `python run.py`

2. If `cloudflared` is not installed, the app will automatically install it for you using winget.

3. Enter the server hostname when prompted (e.g., `mc.example.com`)

4. Keep the window open while playing!

5. In Minecraft, connect to: `localhost`

## Manual Installation

If you prefer to install cloudflared manually:
```
winget install --id Cloudflare.cloudflared --source winget
```

## How It Works

The tool creates a local tunnel using:
```
cloudflared access tcp --hostname <your-hostname> --url localhost:25565
```

This forwards the remote Minecraft server to your local machine on port 25565.