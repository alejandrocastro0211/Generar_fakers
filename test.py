from faker import Faker
alex = Faker()


print(alex.name(), alex.address(), alex.job(), alex.company(), alex.phone_number(), alex.date_time(), alex.date_of_birth())