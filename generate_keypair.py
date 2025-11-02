from stellar_sdk import Keypair
kp = Keypair.random()
print("PUBLIC:", kp.public_key)
print("SECRET:", kp.secret)
