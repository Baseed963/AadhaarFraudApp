def calculate_score(data, fraud_flag, verified):
    """
    Returns a fraud risk score (0-100)
    - Fraud flag: 'Fake' = +70
    - Verification fail = +30
    """
    score = 0
    if fraud_flag == 'Fake':
        score += 70
    if not verified:
        score += 30
    return min(score, 100)
