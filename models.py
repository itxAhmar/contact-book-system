class Contact:
    # Constructor - contact ki information store karo
    def __init__(self, contact_id=None, name="", phone="", email="", address=""):
        self.contact_id = contact_id
        self.name       = name
        self.phone      = phone
        self.email      = email
        self.address    = address

    # Check karo ke name aur phone bhara hua hai
    def is_valid(self):
        if self.name.strip() == "":
            return False
        if self.phone.strip() == "":
            return False
        return True

    # Contact ki info print karo
    def __str__(self):
        return f"Name: {self.name} | Phone: {self.phone}"
