from django import forms
from .models import JobSubmission, WithdrawalRequest

class JobSubmissionForm(forms.ModelForm):
    class Meta:
        model = JobSubmission
        fields = ["answer_or_proof", "screenshot"]
        widgets = {"answer_or_proof": forms.Textarea(attrs={"rows": 4})}
    def clean_answer_or_proof(self):
        value = self.cleaned_data["answer_or_proof"]
        blocked = ["password:", "otp:", "recovery code:", "passcode:"]
        if any(term in value.lower() for term in blocked):
            raise forms.ValidationError("Never submit passwords, OTPs, or recovery codes.")
        return value

class WithdrawalForm(forms.ModelForm):
    class Meta:
        model = WithdrawalRequest
        fields = ["amount", "method", "payment_account"]
