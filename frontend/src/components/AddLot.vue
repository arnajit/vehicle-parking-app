<script>
import axios from "axios";

export default {
    data() {
        return {
            formData: {
                location: "",
                address: "",
                pincode: "",
                price: "",
                max_spots: ""
            },
            error: "",
            success: ""
        };
    },

    methods: {
        addLot() {
            axios.post(
                "http://127.0.0.1:5000/api/add_parkinglot",
                JSON.stringify(this.formData),
                {
                    headers: {
                        "Content-Type": "application/json",
                        "Authorization": `Bearer ${localStorage.getItem("token")}`
                    }
                }
            )
            .then((res) => {
                this.success = "Parking lot added successfully!";
                alert(this.success);
                this.error = "";

                setTimeout(() => {
                    this.$router.push("/dashboard");
                }, 1000);
            })
            .catch((err) => {
                this.error = err.response?.data?.message || "Failed to add parking lot";
                this.success = "";
            });
        }
    }
};
</script>



<template>
    <div class="overlay"></div>

    <div class="container register-wrapper d-flex align-items-center justify-content-center" style="min-height: 100vh;">
        <div class="card shadow p-4" style="width: 100%; max-width: 480px; border-radius: 12px;">

            <h3 class="text-center mb-4 fw-bold">Add Parking Lot</h3>


            <form @submit.prevent="addLot">

                <div class="mb-3">
                    <label class="form-label">Location Name</label>
                    <input 
                        type="text" 
                        class="form-control"
                        v-model="formData.location"
                        placeholder="Enter location name"
                        required
                    >
                </div>

                <div class="mb-3">
                    <label class="form-label">Address</label>
                    <textarea 
                        class="form-control"
                        v-model="formData.address"
                        placeholder="Full address"
                        required
                    ></textarea>
                </div>

                <div class="mb-3">
                    <label class="form-label">Pincode</label>
                    <input 
                        type="text" 
                        class="form-control"
                        v-model="formData.pincode"
                        placeholder="Enter pincode"
                        required
                    >
                </div>

                <div class="mb-3">
                    <label class="form-label">Price per Hour</label>
                    <input 
                        type="number" 
                        class="form-control"
                        v-model="formData.price"
                        placeholder="Parking price (₹)"
                        required
                    >
                </div>

                <div class="mb-3">
                    <label class="form-label">Total Spots</label>
                    <input 
                        type="number" 
                        class="form-control"
                        v-model="formData.max_spots"
                        placeholder="Enter total spots"
                        required
                    >
                </div>

                <button class="btn btn-primary w-100 mb-3">Add Parking Lot</button>
                <button class="btn btn-secondary" @click="$router.back()">Close </button>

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



<style scoped>
body {
    background: url("https://images.unsplash.com/photo-1517142089942-ba376ce32a0a") center/cover no-repeat;
}



.register-wrapper {
    position: relative;
    z-index: 2;
}
</style>
