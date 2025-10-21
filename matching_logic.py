def verify_data(data):
    """
    Verify extracted Aadhaar data with simple checks:
    - Aadhaar number format: 12 digits
    - DOB present
    - Name present
    Returns True if all checks pass, else False
    """
    try:
        aadhaar = data.get('aadhaar_number', '')
        dob = data.get('dob', '')
        name = data.get('name', '')

        if len(aadhaar.replace(' ', '')) == 12 and dob != '' and name != '':
            return True
        return False

    except Exception as e:
        print(f"Verification Error: {e}")
        return False
