import subprocess

# Start Server 1
p1 = subprocess.Popen(["python", "app.py"])

# Start Server 2
p2 = subprocess.Popen(["python", "app2.py"])

# Wait for both to finish
p1.wait()
p2.wait()
