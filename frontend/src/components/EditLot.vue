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

    mounted() {
        this.loadLotData();
    },

    methods: {

        // Load existing lot info
        loadLotData() {
            const lotId = this.$route.params.id;

            axios.get(`http://127.0.0.1:5000/api/parkinglot/${lotId}`, {
                headers: {
                    "Authorization": `Bearer ${localStorage.getItem("token")}`
                }
            })
            .then((res) => {
                console.log(res.data);
                this.formData = res.data;   // backend returns the full object
            })
            .catch((err) => {
                this.error = "Failed to load parking lot data";
            });
        },

        // Update lot
        editLot() {
            const lotId = this.$route.params.id;

            axios.put(
                `http://127.0.0.1:5000/api/edit_parkinglot/${lotId}`,
                JSON.stringify(this.formData),
                {
                    headers: {
                        "Content-Type": "application/json",
                        "Authorization": `Bearer ${localStorage.getItem("token")}`
                    }
                }
            )
            .then((res) => {
                // console.log(res.data)
                this.success = res.data.message;
                alert(this.success);
                this.error = "";
                

                setTimeout(() => {
                    this.$router.push("/dashboard");
                }, 2000);
            })
            .catch((err) => {
                this.error = err?.response?.data?.message || "Failed to update parking lot";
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

            <h3 class="text-center mb-4 fw-bold">Edit Parking Lot</h3>

            <div class="text-center mb-3">
                <img 
                    src="https://cdn-icons-png.flaticon.com/512/3106/3106784.png"
                    style="max-width: 120px; opacity: 0.95;"
                >
            </div>

            <form @submit.prevent="editLot">

                <div class="mb-3">
                    <label class="form-label">Location Name</label>
                    <input type="text" class="form-control"
                        v-model="formData.location"
                        required>
                </div>

                <div class="mb-3">
                    <label class="form-label">Address</label>
                    <textarea class="form-control"
                        v-model="formData.address"
                        required></textarea>
                </div>

                <div class="mb-3">
                    <label class="form-label">Pincode</label>
                    <input type="text" class="form-control"
                        v-model="formData.pincode"
                        required>
                </div>

                <div class="mb-3">
                    <label class="form-label">Price per Hour</label>
                    <input type="number" class="form-control"
                        v-model="formData.price"
                        required>
                </div>

                <div class="mb-3">
                    <label class="form-label">Total Spots</label>
                    <input type="number" class="form-control"
                        v-model="formData.max_spots"
                        required>
                </div>

                <button class="btn btn-warning w-100 mb-3">Update Parking Lot</button>
                <button class="btn btn-danger w-100 mb-3" @click.prevent="$router.push('/dashboard')"> Cancel</button>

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
