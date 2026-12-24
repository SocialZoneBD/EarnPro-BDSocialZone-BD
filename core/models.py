from django.conf import settings
from django.db import models

class Job(models.Model):
    TYPES = [
        ("facebook", "Facebook task"), ("instagram", "Instagram task"),
        ("gmail", "Gmail-related task"), ("math", "Math"),
        ("quiz", "Quiz"), ("typing", "Typing"), ("micro", "Micro Job"),
        ("ad", "Ad / Sponsored content task"),
    ]
    title = models.CharField(max_length=180)
    job_type = models.CharField(max_length=20, choices=TYPES)
    instructions = models.TextField()
    reward = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.title} ({self.get_job_type_display()})"

class JobSubmission(models.Model):
    STATUS = [("pending", "Pending"), ("approved", "Approved"), ("rejected", "Rejected")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    answer_or_proof = models.TextField(help_text="Do not enter passwords, OTPs, recovery codes, or login credentials.")
    screenshot = models.ImageField(upload_to="submission_proofs/", blank=True, null=True)
    status = models.CharField(max_length=12, choices=STATUS, default="pending")
    submitted_at = models.DateTimeField(auto_now_add=True)
    reviewed_at = models.DateTimeField(blank=True, null=True)
    def __str__(self):
        return f"{self.user} - {self.job} - {self.status}"

class WalletTransaction(models.Model):
    TYPES = [("credit", "Credit"), ("debit", "Debit")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    transaction_type = models.CharField(max_length=8, choices=TYPES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    note = models.CharField(max_length=220)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.user}: {self.transaction_type} {self.amount}"

class WithdrawalRequest(models.Model):
    STATUS = [("pending", "Pending"), ("paid", "Paid"), ("rejected", "Rejected")]
    METHODS = [("bkash", "bKash"), ("nagad", "Nagad"), ("usdt", "USDT BEP-20")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=10, choices=METHODS)
    payment_account = models.CharField(max_length=120)
    status = models.CharField(max_length=12, choices=STATUS, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.user} - {self.amount} - {self.status}"

class ServiceListing(models.Model):
    CATEGORIES = [("promotion", "Social Media Promotion"), ("design", "Content & Design"),
                  ("management", "Social Media Management"), ("setup", "Business Profile Setup")]
    seller = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=180)
    category = models.CharField(max_length=20, choices=CATEGORIES)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title
