from services.auth_service import hash_password,verify_password
def test_password_hashing():
    hashed=hash_password("StrongPass123")
    assert hashed!="StrongPass123"
    assert verify_password("StrongPass123",hashed)
    assert not verify_password("wrong",hashed)
