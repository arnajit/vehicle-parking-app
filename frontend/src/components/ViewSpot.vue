<template>
  <div class="container mt-4" v-if="loaded">

    <h3 class="mb-3">Parking Spot Details</h3>

    <div class="card shadow-sm p-4">

      <p><b>Spot ID:</b> {{ spot.spot_id }}</p>
      <p><b>Status:</b> {{ spot.current_status }}</p>
      <p v-if="spot.lot_location"><b>Parking Lot:</b> {{ spot.lot_location }}</p>

      <!-- AVAILABLE -->
      <template v-if="spot.current_status === 'A'">
        <hr />
        <h5 class ="text-success">Available Spot</h5>
        <p>{{ spot.message }}</p>

        <button class="btn btn-danger me-3" @click="deleteSpot">
          Delete Spot
        </button><br>

        <button class="btn btn-secondary" @click="$router.back()">
          Close
        </button>
      </template>

      <!-- RESERVED -->
      <template v-else-if="spot.reservation_status === 'reserved'">
        <hr />
        <h5 class="text-warning">Reserved Spot</h5>

        <p><b>Vehicle Number:</b> {{ spot.vehicle_number }}</p>
        <p><b>Customer ID:</b> {{ spot.customer_id }}</p>
        <p><b>Message:</b> {{ spot.message }}</p>

        <button class="btn btn-secondary" @click="$router.back()">
          Close
        </button>
      </template>

      <!-- ACTIVE -->
      <template v-else-if="spot.reservation_status === 'active'">
        <hr />
        <h5 class="text-danger">Occupied Spot</h5>

        <p><b>Vehicle Number:</b> {{ spot.vehicle_number }}</p>
        <p><b>Customer ID:</b> {{ spot.customer_id }}</p>
        <p><b>Time In:</b> {{ spot.time_in }}</p>
        <p><b>Hours Parked:</b> {{ spot.hours_parked }}</p>
        <p><b>Estimated Cost:</b> ₹{{ spot.estimated_cost }}</p>

        <button class="btn btn-secondary" @click="$router.back()">
          Close
        </button>
      </template>

      <!-- FALLBACK (if API sends unknown) -->
      <template v-else>
        <hr />
        <p>{{ spot.message }}</p>
        <button class="btn btn-secondary" @click="$router.back()">
          Close
        </button>
      </template>

    </div>
  </div>

  <div v-else class="text-center mt-5">
    <h4>Loading spot details...</h4>
  </div>
</template>

<script>
import axios from "axios";

export default {
  data() {
    return {
      spot: null,
      loaded: false
    };
  },

  mounted() {
    this.loadSpot();
  },

  methods: {
    loadSpot() {
      const spotId = this.$route.params.id;

      axios.get(`http://127.0.0.1:5000/api/spot_details/${spotId}`, {
        headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
      })
      .then(res => {
        this.spot = res.data;
        this.loaded = true;
      })
      .catch(() => {
        alert("Failed to load spot details");
        this.$router.back();
      });
    },

    deleteSpot() {
      if (!confirm("Are you sure you want to delete this available spot?"))
        return;

      axios.delete(`http://127.0.0.1:5000/api/delete_spot/${this.spot.spot_id}`, {
        headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
      })
      .then(res => {
        alert(res.data.message);
        this.$router.back();
      })
      .catch(err => {
        alert(err.response?.data?.message || "Failed to delete");
      });
    }
  }
};
</script>

<style scoped>
.card {
  border-radius: 12px;
}
</style>
