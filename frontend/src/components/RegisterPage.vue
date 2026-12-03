<script>
import axios from "axios";
export default {
    data() {
        return {
            formData: {
                email: "",
                password: "",
                fullname: "",
                phone: "",
                address: "",
                pincode: ""
            },
            error: "",
            success: ""
        };
    },

    methods: {
        registerUser() {
            // console.log("to api:", this.formData); for checking what is snet
            axios.post(
                "http://127.0.0.1:5000/api/register",
                JSON.stringify(this.formData),
                {
                    headers: {
                        "Content-Type": "application/json",
                        "Access-Control-Allow-Origin": "*"
                    }
                }
            )
            .then((res) => {
                // console.log(res.data);
                this.success = "Registration successful! Redirecting to Main Page.....";
                this.error = "";

                // Redirect after 2 seconds
                setTimeout(() => {
                    this.$router.push("/");
                }, 3000);
            })
            .catch((err) => {
                console.log(err);
                this.error = err.response?.data?.message || "Registration Failed";
                this.success = "";
            });
        }
    }
};
</script>



<template>
    <div class="overlay"></div>

    <div class="container register-wrapper d-flex align-items-center justify-content-center" style="min-height: 100vh;">
        <div class="card shadow p-4" style="width: 100%; max-width: 450px; border-radius: 12px;">

            <h3 class="text-center mb-4 fw-bold">Create Account</h3>

            <!-- Parking icon -->
            <div class="text-center mb-3">
                <img 
                    src="https://cdn-icons-png.flaticon.com/512/2972/2972185.png"
                    style="max-width: 130px; opacity: 0.95;"
                >
            </div>

            <form @submit.prevent="registerUser">
                <div class="mb-3">
                    <label class="form-label">Email Address (Username)</label>
                    <input 
                        type="email" 
                        class="form-control"
                        v-model="formData.email"
                        placeholder="you@example.com"
                        required
                    >
                </div>


                <div class="mb-3">
                    <label class="form-label">Password</label>
                    <input 
                        type="password" 
                        class="form-control"
                        placeholder="Create password"
                        v-model="formData.password"
                        required
                    >
                </div>

                <div class="mb-3">
                    <label class="form-label">Full Name</label>
                    <input 
                        type="text" 
                        class="form-control"
                        placeholder="Enter your full name"
                         v-model="formData.fullname"
                        required
                    >
                </div>


                <div class="mb-3">
                    <label class="form-label">Phone Number</label>
                    <input 
                        type="tel" 
                        class="form-control"
                        placeholder="+91 98765 43210"
                        v-model="formData.phone"
                        required
                    >
                </div>

                <div class="mb-3">
                    <label class="form-label">Address</label>
                    <textarea 
                        class="form-control"
                        v-model="formData.address"
                        placeholder="Enter your full address"
                        required
                    ></textarea>
                </div>

                <div class="mb-3">
                    <label class="form-label">Pincode</label>
                    <input 
                        type="text" 
                        class="form-control"
                        placeholder="Enter pincode"
                        v-model="formData.pincode"
                        required
                    >
                </div>


                <button class="btn btn-success w-100 mb-3">Register</button>
                <div class="text-center" v-if="error">
                    <small class="text-danger">{{ error }}</small>
                </div>
                <div class="text-center" v-if="success">
                    <small class="text-success">{{ success }}</small>
                </div>
                <div class="text-center">
                    <small class="text-muted">
                        Already have an account?
                        <RouterLink to="/login" class="fw-semibold">Login</RouterLink>
                    </small>
                </div>

            </form>
        </div>
    </div>
</template>

<style scoped>
body {
            background: url("https://images.unsplash.com/photo-1517142089942-ba376ce32a0a") center/cover no-repeat;
            position: relative;
        }

        /* Dark overlay for readability */
        .overlay {
            position: absolute;
            top: 0;
            left: 0;
            height: 100%;
            width: 100%;
            background: rgba(0,0,0,0.45);
        }

        .register-wrapper {
            position: relative;
            z-index: 2;
        }
</style>