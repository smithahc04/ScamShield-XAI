from analysis_engine.transformer_model import predict_threat

text = """
Dear Customer,

Your bank account has been suspended.

Click here immediately to verify your OTP.

https://fake-bank-login.com
"""

result = predict_threat(text)

print(result)