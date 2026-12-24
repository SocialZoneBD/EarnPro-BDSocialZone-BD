from django.contrib import admin, messages
from django.utils import timezone
from .models import Job, JobSubmission, ServiceListing, WalletTransaction, WithdrawalRequest

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title", "job_type", "reward", "is_active", "created_at")
    list_filter = ("job_type", "is_active")
    search_fields = ("title", "instructions")

@admin.register(JobSubmission)
class JobSubmissionAdmin(admin.ModelAdmin):
    list_display = ("user", "job", "status", "submitted_at", "reviewed_at")
    list_filter = ("status", "job__job_type")
    search_fields = ("user__username", "job__title")
    actions = ["approve_submissions", "reject_submissions"]
    @admin.action(description="Approve selected submissions and credit rewards")
    def approve_submissions(self, request, queryset):
        for item in queryset.select_related("job", "user"):
            if item.status != "pending":
                continue
            item.status = "approved"
            item.reviewed_at = timezone.now()
            item.save(update_fields=["status", "reviewed_at"])
            WalletTransaction.objects.create(user=item.user, transaction_type="credit",
                amount=item.job.reward, note=f"Reward: {item.job.title}")
        self.message_user(request, "Approved submissions credited.", messages.SUCCESS)
    @admin.action(description="Reject selected submissions")
    def reject_submissions(self, request, queryset):
        queryset.filter(status="pending").update(status="rejected", reviewed_at=timezone.now())

admin.site.register(ServiceListing)
@admin.register(WalletTransaction)
class WalletTransactionAdmin(admin.ModelAdmin):
    list_display = ("user", "transaction_type", "amount", "note", "created_at")
    list_filter = ("transaction_type",)
    search_fields = ("user__username", "note")

@admin.register(WithdrawalRequest)
class WithdrawalRequestAdmin(admin.ModelAdmin):
    list_display = ("user", "amount", "method", "payment_account", "status", "created_at")
    list_filter = ("status", "method")
    actions = ["mark_paid", "reject_requests"]
    @admin.action(description="Mark selected withdrawals as paid and debit wallet")
    def mark_paid(self, request, queryset):
        for item in queryset.select_related("user"):
            if item.status != "pending":
                continue
            item.status = "paid"
            item.save(update_fields=["status"])
            WalletTransaction.objects.create(user=item.user, transaction_type="debit",
                amount=item.amount, note=f"Withdrawal paid via {item.method}")
    @admin.action(description="Reject selected withdrawals")
    def reject_requests(self, request, queryset):
        queryset.filter(status="pending").update(status="rejected")
