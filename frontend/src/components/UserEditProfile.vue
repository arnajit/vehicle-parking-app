<template>
    <div class="overlay"></div>

    <div class="container edit-wrapper d-flex align-items-center justify-content-center" style="min-height: 50vh;">
        <div class="card shadow p-4" style="width: 100%; max-width: 450px; border-radius: 12px;">

            <h3 class="text-center mb-4 fw-bold">Edit Profile</h3>

            <form @submit.prevent="updateProfile">

                <div class="mb-3">
                    <label class="form-label">Full Name</label>
                    <input 
                        type="text" 
                        class="form-control"
                        v-model="formData.fullname"
                        required
                    >
                </div>

                <div class="mb-3">
                    <label class="form-label">Email</label>
                    <input 
                        type="email" 
                        class="form-control"
                        v-model="formData.email"
                        disabled
                    >
                </div>

                <div class="mb-3">
                    <label class="form-label">Phone Number</label>
                    <input 
                        type="tel" 
                        class="form-control"
                        v-model="formData.phone"
                        placeholder="9876543210"
                        pattern="[0-9]{10}"
                        required
                    >
                </div>

                <div class="mb-3">
                    <label class="form-label">Address</label>
                    <textarea 
                        class="form-control"
                        v-model="formData.address"
                        required
                    ></textarea>
                </div>

                <div class="mb-3">
                    <label class="form-label">Pincode</label>
                    <input 
                        type="number" 
                        class="form-control"
                        v-model="formData.pincode"
                        required
                    >
                </div>

                <button class="btn btn-success w-100 mb-3">Save Changes</button>
                <button class="btn btn-danger w-100 mb-3" @click="$router.back()">Cancel</button>
                <div class="text-center" v-if="error">
                    <small class="text-danger">{{ error }}</small>
                </div>

                <div class="text-center" v-if="success">
                    <small class="text-success">{{ success }}</small>
                </div>      

            </form>
        </div>
    </div>
</template>



<script>
import axios from "axios";

export default {
    data() {
        return {
            formData: {
                fullname: "",
                email: "",
                phone: "",
                address: "",
                pincode: ""
            },
            error: "",
            success: ""
        };
    },

    mounted() {
        this.loadUser();
    },

    methods: {
        async loadUser() {
            const id = localStorage.getItem("usrid");

            try {
                const res = await axios.get(
                    `http://127.0.0.1:5000/api/user/get_user/${id}`,
                    {
                        headers: {
                            Authorization: "Bearer " + localStorage.getItem("token")
                        }
                    }
                );
                console.log(res.data);       
                this.formData = res.data;
                

            } catch (err) {
                this.error = "Unable to load user details.";
            }
        },

        async updateProfile() {
            const id = localStorage.getItem("usrid");

            try {
                const res = await axios.put(
                    `http://127.0.0.1:5000/api/user/update_user/${id}`,
                    this.formData,
                    {
                        headers: {
                            Authorization: "Bearer " + localStorage.getItem("token")
                        }
                    }
                );
                this.success = "Profile updated successfully!";
               
                this.error = "";

                // Update local storage after success
                localStorage.setItem("fullname", this.formData.fullname);
                localStorage.setItem("phone", this.formData.phone);
                localStorage.setItem("address", this.formData.address);
                localStorage.setItem("pincode", this.formData.pincode);
                setTimeout(() => {
                    this.$router.push("/dashboard");
                }, 1000);

            } catch (err) {
                this.error = err.response?.data?.message || "Update failed";
                this.success = "";
            }
        }
    }
};
</script>



<style scoped>
body {
    background: url("https://images.unsplash.com/photo-1517142089942-ba376ce32a0a") center/cover no-repeat;
    position: relative;
}

/* Overlay */
.overlay {
    position: absolute;
    top: 0;
    left: 0;
    height: 100%;
    width: 100%;
    background: rgba(0,0,0,0.45);
}

.edit-wrapper {
    position: relative;
    z-index: 2;
}
</style>
