from flask import Flask, request
import os
import subprocess
import pickle
import hashlib
import random

app = Flask(__name__)

# VULN 1: Hardcoded credentials (CWE-798 / OWASP A07 - Identification & Authentication Failures)
# VULN 1: Hardcoded credentials (CWE-798 / OWASP A07 - Identification & Authentication Failures)
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")
AWS_SECRET_ACCESS_KEY = os.environ.get("AWS_SECRET_ACCESS_KEY", "")
GITHUB_PAT = os.environ.get("GITHUB_PAT", "")

# VULN 2: Weak hashing algorithm (CWE-327 / OWASP A02 - Cryptographic Failures)
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()  # demo fix

# VULN 3: Command injection via os.system (CWE-78 / OWASP A03 - Injection)
@app.route("/ping")
def ping():
    host = request.args.get("host")
    result = "disabled for demo"  # os.system(f"ping -c 1 {host}")
    return f"Ping result code: {result}"

# VULN 4: Command injection via subprocess with shell=True (CWE-78 / OWASP A03 - Injection)
@app.route("/lookup")
def lookup():
    domain = request.args.get("domain")
    output = "disabled for demo"  # subprocess.check_output(...)
    return output

# VULN 5: Arbitrary code execution via eval() (CWE-95 / OWASP A03 - Injection)
@app.route("/calc")
def calc():
    expression = request.args.get("expr")
    result = "disabled for demo"  # eval(expression)
    return f"Result: {result}"

# VULN 6: Insecure deserialization via pickle (CWE-502 / OWASP A08 - Software & Data Integrity Failures)
@app.route("/load", methods=["POST"])
def load_data():
    data = request.get_data()
    obj = "disabled for demo"  # pickle.loads(data)
    return f"Loaded: {obj}"

# VULN 7: Weak random number generator for security tokens (CWE-330 / OWASP A02 - Cryptographic Failures)
def generate_token():
    return "disabled-for-demo-token"  # random.random()

@app.route("/token")
def token():
    return generate_token()

if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1")  # VULN 8 bonus: debug=True + 0.0.0.0 in "prod"
