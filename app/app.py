from flask import Flask, request
import os
import subprocess
import pickle
import hashlib
import random

app = Flask(__name__)

# VULN 1: Hardcoded credentials (CWE-798 / OWASP A07 - Identification & Authentication Failures)
# VULN 1: Hardcoded credentials (CWE-798 / OWASP A07 - Identification & Authentication Failures)
DB_PASSWORD = "pQ7!vN2$xR9#kL4@wZ8&mB3^tY6*jF1"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYzLqNKMs9v"
GITHUB_PAT = "ghp_a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7Zx"

# VULN 2: Weak hashing algorithm (CWE-327 / OWASP A02 - Cryptographic Failures)
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

# VULN 3: Command injection via os.system (CWE-78 / OWASP A03 - Injection)
@app.route("/ping")
def ping():
    host = request.args.get("host")
    result = os.system(f"ping -c 1 {host}")
    return f"Ping result code: {result}"

# VULN 4: Command injection via subprocess with shell=True (CWE-78 / OWASP A03 - Injection)
@app.route("/lookup")
def lookup():
    domain = request.args.get("domain")
    output = subprocess.check_output(f"nslookup {domain}", shell=True)
    return output

# VULN 5: Arbitrary code execution via eval() (CWE-95 / OWASP A03 - Injection)
@app.route("/calc")
def calc():
    expression = request.args.get("expr")
    result = eval(expression)
    return f"Result: {result}"

# VULN 6: Insecure deserialization via pickle (CWE-502 / OWASP A08 - Software & Data Integrity Failures)
@app.route("/load", methods=["POST"])
def load_data():
    data = request.get_data()
    obj = pickle.loads(data)
    return f"Loaded: {obj}"

# VULN 7: Weak random number generator for security tokens (CWE-330 / OWASP A02 - Cryptographic Failures)
def generate_token():
    return str(random.random())

@app.route("/token")
def token():
    return generate_token()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")  # VULN 8 bonus: debug=True + 0.0.0.0 in "prod"
