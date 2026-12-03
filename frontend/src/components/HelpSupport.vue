<template>
    <div class="overlay"></div>

    <div class="container help-wrapper d-flex align-items-center justify-content-center" style="min-height: 70vh;">
        <div class="card shadow p-4" style="width: 100%; max-width: 600px; border-radius: 12px;">

            <h3 class="text-center mb-4 fw-bold">Help & Support</h3>

            <p class="mb-3">
                If you need any help, feel free to contact us using the details below.
            </p>

            <ul class="list-group">
                <li class="list-group-item">
                    📞 <strong>Phone:</strong> +91 9876543210
                </li>
                <li class="list-group-item">
                    📧 <strong>Email:</strong> support@parkingapp.com
                </li>
                <li class="list-group-item">
                    🕒 <strong>Support Hours:</strong> 9 AM to 6 PM (Mon–Sat)
                </li>
            </ul>

            <div class="mt-4">
                <h5 class="fw-bold">Frequently Asked Questions</h5>
                <p><strong>Q:</strong> How to edit my profile?</p>
                <p><strong>A:</strong> Go to Dashboard → Edit Profile.</p>

                <p><strong>Q:</strong> I forgot my password. What should I do?</p>
                <p><strong>A:</strong> Contact support to reset your password.</p>
            </div>
            <button class="close-btn" @click="$router.back()">Close</button>
        </div>
    </div>
</template>

<style scoped>
.overlay {
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    background: rgba(0,0,0,0.45);
}

.help-wrapper {
    position: relative;
    z-index: 2;
}

body {
    background: url("https://images.unsplash.com/photo-1517142089942-ba376ce32a0a") center/cover fixed no-repeat;
}
</style>
