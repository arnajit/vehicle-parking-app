<template>
  <div class="container my-4">

    <!-- TITLE -->
    <div class="section-title text-center mb-4">
      Release the Parking Spot
    </div>

    <div class="card shadow-sm p-4 booking-box">

      <!-- Spot ID -->
      <div class="form-group row mb-3">
        <label class="col-sm-3 col-form-label fw-bold">Spot ID :</label>
        <div class="col-sm-9">
          <input type="text" class="form-control" :value="spotId" disabled>
        </div>
      </div>

      <!-- Vehicle Number -->
      <div class="form-group row mb-3">
        <label class="col-sm-3 col-form-label fw-bold">Vehicle Number :</label>
        <div class="col-sm-9">
          <input type="text" class="form-control" :value="vehicle" disabled>
        </div>
      </div>

      <!-- Parking Time -->
      <div class="form-group row mb-3">
        <label class="col-sm-3 col-form-label fw-bold">Parking Time :</label>
        <div class="col-sm-9">
          <input type="text" class="form-control" :value="format(parkingTime)" disabled>
        </div>
      </div>

      <!-- Releasing Time -->
      <div class="form-group row mb-3">
        <label class="col-sm-3 col-form-label fw-bold">Releasing Time :</label>
        <div class="col-sm-9">
          <input type="text" class="form-control" :value="format(releaseTime)" disabled>
        </div>
      </div>

      <!-- Total Cost -->
      <div class="form-group row mb-4">
        <label class="col-sm-3 col-form-label fw-bold">Total Cost :</label>
        <div class="col-sm-9">
          <input type="text" class="form-control" :value="'₹ ' + totalCost" disabled>
        </div>
      </div>

      <!-- Buttons -->
      <div class="text-center mt-3">
        <button class="btn btn-danger px-4 me-3" @click="releaseSpot">
          Release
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
      reservationId: "",
      spotId: "",
      vehicle: "",
      parkingTime: "",
      releaseTime: "",
      totalCost: ""
    };
  },

  mounted() {
    this.reservationId = this.$route.params.reservation_id;

    axios.get(`http://127.0.0.1:5000/api/user_release_details/${this.reservationId}`, {
      headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
    })
    .then(res => {
      this.spotId = res.data.spot_id;
      this.vehicle = res.data.vehicle_number;
      this.parkingTime = res.data.parking_time;
      this.releaseTime = res.data.release_time;
      this.totalCost = res.data.total_cost;
    })
    .catch(err => {
      alert(err.response?.data?.message || "Unable to fetch release details");
      this.$router.back();
    });
  },

  methods: {
    format(t) {
      return new Date(t).toLocaleString();
    },

    releaseSpot() {
      if (!confirm("Are you sure you want to release this spot?")) return;

      axios.post(
        "http://127.0.0.1:5000/api/user_release_spot",
        { reservation_id: this.reservationId },
        { headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } }
      )
      .then(() => {
        alert("Parking spot released successfully!");
        this.$router.push("/dashboard");
      })
      .catch(err => {
        alert(err.response?.data?.message || "Failed to release spot");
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
