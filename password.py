def is_valid_password(pw):
    """비밀번호는 8자 이상 16자 이하여야 한다."""
    return 8 <= len(pw) <= 16