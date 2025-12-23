import subprocess
import shutil
import sys
import os


def find_cloudflared():
    """Find cloudflared executable path. Returns path if found, None otherwise."""
    # First try shutil.which
    path = shutil.which("cloudflared")
    if path is not None:
        return path
    
    # Check common installation paths on Windows
    common_paths = [
        os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Links\cloudflared.exe"),
        os.path.expandvars(r"%ProgramFiles%\cloudflared\cloudflared.exe"),
        os.path.expandvars(r"%ProgramFiles(x86)%\cloudflared\cloudflared.exe"),
        os.path.expandvars(r"%LOCALAPPDATA%\Programs\cloudflared\cloudflared.exe"),
        os.path.expandvars(r"%USERPROFILE%\cloudflared\cloudflared.exe"),
        os.path.expandvars(r"%USERPROFILE%\.cloudflared\cloudflared.exe"),
    ]
    
    for path in common_paths:
        if os.path.exists(path):
            return path
    
    # Try to find it via where command on Windows
    try:
        result = subprocess.run(
            ["where", "cloudflared"],
            capture_output=True,
            text=True,
            check=True
        )
        path = result.stdout.strip().split('\n')[0]
        if path and os.path.exists(path):
            return path
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass
    
    return None


def install_cloudflared():
    """Install cloudflared using winget."""
    print("cloudflared is not installed. Installing via winget...")
    print("-" * 50)
    
    try:
        subprocess.run(
            ["winget", "install", "--id", "Cloudflare.cloudflared", "--source", "winget", "--accept-source-agreements", "--accept-package-agreements"],
        )
        print("-" * 50)
        
        # Check if installation succeeded by verifying cloudflared works
        if find_cloudflared():
            print("cloudflared installed successfully!")
        else:
            print("cloudflared installed. Please restart this application for PATH changes to take effect.")
        
        input("Press Enter to exit...")
        sys.exit(0)
        
    except FileNotFoundError:
        print("winget is not available on this system.")
        print("Please install cloudflared manually from: https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/install-and-setup/installation/")
        input("Press Enter to exit...")
        sys.exit(1)


def run_tunnel(cloudflared_path, hostname):
    """Run the cloudflared tunnel with the specified hostname."""
    command = [cloudflared_path, "access", "tcp", "--hostname", hostname, "--url", "localhost:25565"]
    
    print("=" * 50)
    print("MINECRAFT CLOUDFLARE TUNNEL")
    print("=" * 50)
    print(f"\nConnecting to: {hostname}")
    print(f"Local address: localhost:25565")
    print("\n" + "=" * 50)
    print("IMPORTANT: Keep this window open while playing!")
    print("In Minecraft, connect to: localhost")
    print("=" * 50 + "\n")
    
    try:
        # Run cloudflared and stream output
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1
        )
        
        # Stream the output
        for line in process.stdout:
            print(line, end="")
        
        process.wait()
        
    except KeyboardInterrupt:
        print("\n\nTunnel closed by user.")
    except Exception as e:
        print(f"\nError running tunnel: {e}")
    
    input("\nPress Enter to exit...")


def main():
    print("=" * 50)
    print("Cloudflare Minecraft Server Helper")
    print("=" * 50 + "\n")
    
    # Check if cloudflared is installed
    cloudflared_path = find_cloudflared()
    if not cloudflared_path:
        install_cloudflared()
        # Try to find it again after installation
        cloudflared_path = find_cloudflared()
        if not cloudflared_path:
            print("Error: Could not find cloudflared after installation.")
            input("Press Enter to exit...")
            sys.exit(1)
    
    print(f"✓ cloudflared found: {cloudflared_path}\n")
    
    # Get the hostname from the user
    hostname = input("Enter the server hostname (e.g., mc.example.com): ").strip()
    
    if not hostname:
        print("Error: Hostname cannot be empty.")
        input("Press Enter to exit...")
        sys.exit(1)
    
    print()
    run_tunnel(cloudflared_path, hostname)


if __name__ == "__main__":
    main()
