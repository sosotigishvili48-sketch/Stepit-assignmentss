from functools import wraps

# 1. Global Scope
SYSTEM_ACTIVE = True
GLOBAL_AUDIT_LOG = []


# 2. Decorator
def audit_system(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if SYSTEM_ACTIVE:
            GLOBAL_AUDIT_LOG.append(
                f"გამოძახებულია ფუნქცია: {func.__name__}"
            )
            return func(*args, **kwargs)
        else:
            raise RuntimeError("სისტემა გამორთულია!")

    return wrapper


# 3. Closure & Enclosing
def create_account_generator(initial_balance):
    balance = initial_balance
    transaction_id = 0

    # 4. Generator & Decorator
    @audit_system
    def transaction_generator(transactions):
        nonlocal balance, transaction_id

        for amount in transactions:
            transaction_id += 1
            balance += amount

            yield {
                "Transaction ID": transaction_id,
                "Amount": amount,
                "Balance": balance
            }

    return transaction_generator


#5. Program Execution
account = create_account_generator(1000)

transactions = [200, -100, 500, -50]

for transaction in account(transactions):
    print(transaction)

print("\nAudit Log:")
for log in GLOBAL_AUDIT_LOG:
    print(log)