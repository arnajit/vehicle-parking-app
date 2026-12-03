<template>
    <div class="overlay"></div>

    <div class="container rules-wrapper d-flex align-items-center justify-content-center" style="min-height: 70vh;">
        <div class="card shadow p-4" style="width: 100%; max-width: 600px; border-radius: 12px;">

            <h3 class="text-center mb-4 fw-bold">Parking Rules</h3>

            <ol class="list-group list-group-numbered">
                <li class="list-group-item">
                    Only registered users can park in the designated areas.
                </li>
                <li class="list-group-item">
                    Parking slots must be used only within the allocated time.
                </li>
                <li class="list-group-item">
                    Vehicles must be parked within painted lines.
                </li>
                <li class="list-group-item">
                    No honking or loud music inside premises.
                </li>
                <li class="list-group-item">
                    Violations may lead to penalties or suspension.
                </li>
            </ol>

            <p class="mt-4 text-muted text-center">
                Please follow all rules to maintain safety and discipline in the premises.
            </p>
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

.rules-wrapper {
    position: relative;
    z-index: 2;
}

body {
    background: url("https://images.unsplash.com/photo-1517142089942-ba376ce32a0a") center/cover fixed no-repeat;
}
</style>
