from flask import Flask, render_template

app = Flask(__name__)

# Command data grouped by category. Each category becomes its own
# "sector" section on the page.
COMMAND_SECTORS = [
    {
        "id": "navigation",
        "name": "Navigation & Files",
        "designation": "SECTOR 01",
        "commands": [
            {"cmd": "pwd", "desc": "Print the current working directory."},
            {"cmd": "ls -la", "desc": "List all files, including hidden ones, in long format."},
            {"cmd": "cd ~/path", "desc": "Change directory to the given path."},
            {"cmd": "mkdir -p dir", "desc": "Create a directory, including parent folders."},
            {"cmd": "rm -rf dir", "desc": "Remove a directory and its contents recursively."},
            {"cmd": "cp -r src dest", "desc": "Copy a file or directory recursively."},
            {"cmd": "mv src dest", "desc": "Move or rename a file or directory."},
            {"cmd": "touch file", "desc": "Create an empty file or update its timestamp."},
        ],
    },
    {
        "id": "permissions",
        "name": "Permissions & Ownership",
        "designation": "SECTOR 02",
        "commands": [
            {"cmd": "chmod 755 file", "desc": "Set read/write/execute permissions on a file."},
            {"cmd": "chmod +x script.sh", "desc": "Make a script executable."},
            {"cmd": "chown user:group file", "desc": "Change the owner and group of a file."},
            {"cmd": "sudo command", "desc": "Run a command with superuser privileges."},
            {"cmd": "passwd", "desc": "Change the password for the current user."},
        ],
    },
    {
        "id": "process",
        "name": "Process Control",
        "designation": "SECTOR 03",
        "commands": [
            {"cmd": "ps aux", "desc": "List all running processes with details."},
            {"cmd": "top", "desc": "Display live, real-time process activity."},
            {"cmd": "htop", "desc": "Interactive, colorized process viewer."},
            {"cmd": "kill -9 PID", "desc": "Force-terminate a process by its ID."},
            {"cmd": "killall name", "desc": "Terminate all processes matching a name."},
            {"cmd": "bg / fg", "desc": "Resume a job in the background or foreground."},
            {"cmd": "nohup cmd &", "desc": "Run a command immune to hangups, in the background."},
            {"cmd": "jobs", "desc": "List active jobs in the current shell session."},
        ],
    },
    {
        "id": "networking",
        "name": "Networking",
        "designation": "SECTOR 04",
        "commands": [
            {"cmd": "ping host", "desc": "Send ICMP packets to test connectivity."},
            {"cmd": "curl -O url", "desc": "Download a file from a URL."},
            {"cmd": "wget url", "desc": "Retrieve files from the web via HTTP/FTP."},
            {"cmd": "ssh user@host", "desc": "Open a secure shell session to a remote host."},
            {"cmd": "scp file user@host:path", "desc": "Securely copy a file to a remote host."},
            {"cmd": "netstat -tulpn", "desc": "Show listening ports and related processes."},
            {"cmd": "ip a", "desc": "Display network interfaces and IP addresses."},
            {"cmd": "dig domain", "desc": "Query DNS records for a domain."},
        ],
    },
    {
        "id": "search",
        "name": "Search & Text",
        "designation": "SECTOR 05",
        "commands": [
            {"cmd": "grep -r 'text' .", "desc": "Recursively search for text within files."},
            {"cmd": "find . -name '*.py'", "desc": "Find files matching a name pattern."},
            {"cmd": "locate file", "desc": "Quickly find files using a prebuilt index."},
            {"cmd": "sed 's/a/b/g' file", "desc": "Stream-edit text, replacing occurrences."},
            {"cmd": "awk '{print $1}'", "desc": "Extract and process columns of text."},
            {"cmd": "cat file | less", "desc": "View file contents one page at a time."},
            {"cmd": "diff file1 file2", "desc": "Compare two files line by line."},
        ],
    },
    {
        "id": "system",
        "name": "System Info",
        "designation": "SECTOR 06",
        "commands": [
            {"cmd": "uname -a", "desc": "Print kernel and system information."},
            {"cmd": "df -h", "desc": "Show disk space usage in human-readable form."},
            {"cmd": "du -sh dir", "desc": "Show the total size of a directory."},
            {"cmd": "free -h", "desc": "Display available and used memory."},
            {"cmd": "uptime", "desc": "Show how long the system has been running."},
            {"cmd": "whoami", "desc": "Print the current logged-in user."},
            {"cmd": "history", "desc": "List previously run shell commands."},
        ],
    },
    {
        "id": "packages",
        "name": "Package Management",
        "designation": "SECTOR 07",
        "commands": [
            {"cmd": "apt update && apt upgrade", "desc": "Refresh and upgrade installed packages."},
            {"cmd": "apt install pkg", "desc": "Install a new package via APT."},
            {"cmd": "apt remove pkg", "desc": "Uninstall a package via APT."},
            {"cmd": "dpkg -l", "desc": "List all installed Debian packages."},
            {"cmd": "snap install pkg", "desc": "Install a package from the Snap Store."},
        ],
    },
    {
        "id": "compression",
        "name": "Archives & Compression",
        "designation": "SECTOR 08",
        "commands": [
            {"cmd": "tar -czvf out.tar.gz dir", "desc": "Create a compressed tarball of a directory."},
            {"cmd": "tar -xzvf file.tar.gz", "desc": "Extract a gzip-compressed tarball."},
            {"cmd": "zip -r out.zip dir", "desc": "Compress a directory into a zip archive."},
            {"cmd": "unzip file.zip", "desc": "Extract the contents of a zip archive."},
        ],
    },
]

@app.route("/")
def index():
    total_commands = sum(len(sector["commands"]) for sector in COMMAND_SECTORS)
    return render_template(
        "index.html",
        sectors=COMMAND_SECTORS,
        total_commands=total_commands,
        total_sectors=len(COMMAND_SECTORS),
    )


if __name__ == "__main__":
    app.run(debug=True)
