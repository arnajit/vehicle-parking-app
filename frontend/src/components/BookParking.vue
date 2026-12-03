<template>
  <div class="container my-4">

    <!-- TITLE -->
    <div class="section-title text-center mb-4">
      Book the Parking Spot
    </div>

    <div class="card shadow-sm p-4 booking-box">

      <!-- Spot ID -->
      <div class="form-group row mb-3">
        <label class="col-sm-3 col-form-label fw-bold">Spot ID :</label>
        <div class="col-sm-9">
          <input type="text" class="form-control" :value="spotId" disabled>
        </div>
      </div>

      <!-- Lot ID -->
      <div class="form-group row mb-3">
        <label class="col-sm-3 col-form-label fw-bold">Lot ID :</label>
        <div class="col-sm-9">
          <input type="text" class="form-control" :value="lotId" disabled>
        </div>
      </div>

      <!-- User ID -->
      <div class="form-group row mb-3">
        <label class="col-sm-3 col-form-label fw-bold">User ID :</label>
        <div class="col-sm-9">
          <input type="text" class="form-control" :value="userId" disabled>
        </div>
      </div>

      <!-- Vehicle Number -->
      <div class="form-group row mb-4">
        <label class="col-sm-3 col-form-label fw-bold">Vehicle Number :</label>
        <div class="col-sm-9">
          <input v-model="vehicle" type="text" class="form-control" placeholder="Enter vehicle number">
        </div>
      </div>

      <!-- Buttons -->
      <div class="text-center mt-3">
        <button class="btn btn-primary px-4 me-3" @click="reserveSpot">
          Reserve
        </button>

        <button class="btn btn-secondary px-4" @click="$router.back()">
          Cancel
        </button>
      </div>

    </div>
  </div>
</template>

<script>
import axios from "axios";

export default {
  data() {
    return {
      lotId: "",
      spotId: "",
      userId: "",
      vehicle: ""
    };
  },

  mounted() {
    this.lotId = this.$route.params.lotId;
    this.userId = "";

    // Fetch pre-booking spot 
    axios.get(`http://127.0.0.1:5000/api/pre_booking_details/${this.lotId}`, {
      headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
    })
    .then(res => {
      this.spotId = res.data.spot_id;
      this.userId= res.data.user_id;
      console.log("Auto-assigned spot:", this.spotId);
    })
    .catch(err => {
      alert(err.response?.data?.message || "Error fetching spot details");
      this.$router.back();
    });
  },

  methods: {
    reserveSpot() {
      if (!this.vehicle.trim()) {
        alert("Please enter your vehicle number");
        return;
      }

      axios.post(
        "http://127.0.0.1:5000/api/reserve_spot",
        {
          lot_id: this.lotId,
          spot_id: this.spotId,
          vehicle_number: this.vehicle
        },
        {
          headers: {
            Authorization: `Bearer ${localStorage.getItem("token")}`
          }
        }
      )
      .then((res) => {
        alert("Spot reserved successfully!");
        this.$router.push("/dashboard");
      })
      .catch((err) => {
        alert(err.response.data?.message || "Reservation failed");
      });
    }
  }
};
</script>

<style scoped>
.section-title {
  background-color: #fff3cd;
  padding: 12px 16px;
  border-radius: 10px;
  font-weight: 600;
  border: 2px solid #ffeeba;
}

.booking-box {
  border-radius: 14px;
}

.form-control[disabled] {
  background: #fafafa;
  color: #555;
  font-weight: 600;
}
</style>
