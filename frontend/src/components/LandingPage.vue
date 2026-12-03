<script>
export default {
    methods: {
        goLogin() {
            this.$router.push("/login");
        },
        goRegister() {
            this.$router.push("/register");
        }
    }
};
</script>

<template>
    <div class="landing-container">
        <div class="overlay"></div>

        <div class="content">
            <h1 class="title">Smart Vehicle Parking System</h1>
            <p class="subtitle">Find, book & manage parking spots effortlessly.</p>

            <div class="btn-group">
                <button @click="goLogin" class="btn login-btn">Login</button>
                <button @click="goRegister" class="btn register-btn">Register</button>
            </div>
        </div>
    </div>
</template>

<style scoped>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

.landing-container {
    position: relative;
    height: 100vh;
    width: 100%;
    background-image: url('/parking.png');  /* ensure parking.png is in public folder */
    background-size: cover;
    background-repeat: no-repeat;
    background-position: center center;
    display: flex;
    justify-content: center;
    align-items: center;
    color: white;
}

.overlay {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 0, 0, 0.80); /* simple darker overlay */
}

.content {
    position: relative;
    text-align: center;
    z-index: 2;

    padding: 40px 30px;
    border-radius: 14px;

    background: rgba(0, 0, 0, 0.40);  /* light black glass background */
}

/* ⭐ SIMPLE CLEAN HEADING */
.title {
    font-size: 3rem;
    font-weight: 700;
    margin-bottom: 12px;
    color: white;

    /* minimal soft shadow */
    text-shadow: 0 0 6px rgba(0,0,0,0.6);
}

.subtitle {
    font-size: 1.3rem;
    opacity: 0.9;
    margin-bottom: 40px;
}

.btn-group {
    display: flex;
    justify-content: center;
    gap: 22px;
}

.btn {
    padding: 14px 35px;
    font-size: 1.2rem;
    font-weight: 600;
    border-radius: 10px;
    border: none;
    cursor: pointer;
    transition: 0.3s ease;
}

/* Login button */
.login-btn {
    background: #007bff;
    color: white;
}
.login-btn:hover {
    background: #0064cc;
}

/* Register button */
.register-btn {
    background: #28a745;
    color: white;
}
.register-btn:hover {
    background: #1f8c39;
}

/* Responsive */
@media (max-width: 768px) {
    .title { font-size: 2.2rem; }
    .subtitle { font-size: 1.1rem; }
    .btn { padding: 12px 24px; font-size: 1rem; }
}
</style>
