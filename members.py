from abc import ABC, abstractmethod

class Members(ABC):
    _next_id = 1

    def __init__(self, name, age, months):
        self._member_id = Members._next_id
        Members._next_id += 1

        self.name = name
        self.age = age
        self.months = months

    @property
    def member_id(self):
        return self._member_id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("name must be a non-empty string")
        self._name = value.strip()

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if not isinstance(value, int):
            raise ValueError("age must be an integer")
        if value < 12 or value > 80:
            raise ValueError("age must be between 12 and 80")
        self._age = value

    @property
    def months(self):
        return self._months

    @months.setter
    def months(self, value):
        if not isinstance(value, int):
            raise ValueError("months must be an integer")
        if value < 1 or value > 24:
            raise ValueError("months must be between 1 and 24")
        self._months = value

    # -------------------- Abstract Methods --------------------
    @abstractmethod
    def calculate_fees(self):
        pass

    @abstractmethod
    def to_dict(self):
        pass

    @abstractmethod
    def member_type(self):
        pass


    def __str__(self):
        return (
            f"Member ID: {self._member_id}\n"
            f"Name: {self._name}\n"
            f"Age: {self._age}\n"
            f"Months: {self._months}\n"
            f"Type: {self.member_type()}\n"
            f"Fees: {self.calculate_fees():.2f}$\n"
        )


class RegularMember(Members):
    monthly_fee = 50

    def __init__(self, name, age, months):
        super().__init__(name, age, months)

    def calculate_fees(self):
        return self.monthly_fee * self.months

    def member_type(self):
        return "Regular"

    def to_dict(self):
        return {
            "type": "RegularMember",
            "member_id": self._member_id,
            "name": self._name,
            "age": self._age,
            "months": self._months,
        }



class VipMember(Members):
    MONTHLY_FEE = 100
    TRAINER_FEE = 30

    def __init__(self, name, age, months, has_personal_trainer):
        super().__init__(name, age, months)
        self.has_personal_trainer = has_personal_trainer

    @property
    def has_personal_trainer(self):
        return self._has_personal_trainer

    @has_personal_trainer.setter
    def has_personal_trainer(self, value):
        if not isinstance(value, bool):
            raise ValueError("has_personal_trainer must be a boolean")
        self._has_personal_trainer = value

    def calculate_fees(self):
        total = self.MONTHLY_FEE * self.months
        if self.has_personal_trainer:
            total += self.TRAINER_FEE * self.months
        return total

    def member_type(self):
        return "VIP"

    def to_dict(self):
        return {
            "type": "VipMember",
            "member_id": self._member_id,
            "name": self._name,
            "age": self._age,
            "months": self._months,
            "has_personal_trainer": self._has_personal_trainer
        }

    def __str__(self):
        trainer = "Yes" if self.has_personal_trainer else "No"
        return (
            f"Member ID: {self._member_id}\n"
            f"Name: {self._name}\n"
            f"Age: {self._age}\n"
            f"Months: {self._months}\n"
            f"Type: {self.member_type()}\n"
            f"Trainer: {trainer}\n"
            f"Fees: {self.calculate_fees():.2f}$\n"
        )



