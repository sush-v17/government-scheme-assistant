import sys
sys.path.append('backend')
try:
    import auth
    h = auth.get_password_hash("test")
    print("Hash:", h)
except Exception as e:
    import traceback
    traceback.print_exc()
