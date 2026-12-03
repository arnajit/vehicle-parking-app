<template>
  <div class="container my-4">

    <!-- QUICK ACTIONS -->
    <div class="section-title mb-3">Quick Actions</div>

    <div class="row mb-4">
      <div class="col-md-4 mb-3">
        <button  @click="$router.push('/dashboard/searchparking')" class="btn btn-primary quick-btn">Search & Book Parking</button>
      </div>
      <div class="col-md-4 mb-3">
        <button @click="$router.push('/dashboard/help')" class="btn btn-warning quick-btn">Help & Support</button>
      </div>
      <div class="col-md-4 mb-3">
        <button @click="$router.push('/dashboard/parkingrules')" class="btn btn-secondary quick-btn">Parking Rules</button>
      </div>
    </div>

    <!-- RECENT HISTORY -->
    <div class="section-title mb-3">Recent Parking History</div>

    <div class="card shadow-sm mb-4">
      <div class="card-body">

        <table class="table table-bordered align-middle">
          <thead class="table-light">
            <tr>
              <th>ID</th>
              <th>Location</th>
              <th>Vehicle No</th>
              <th>Timestamp</th>
              <th>Status</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="h in history" :key="h.reservation_id">
              <td>{{ h.reservation_id }}</td>
              <td>{{ h.lot_location }}</td>
              <td>{{ h.vehicle_number }}</td>

              <td>
                <div><b>In:</b> {{ format(h.time_in) }}</div>
                <div><b>Out:</b> {{ format(h.time_out) }}</div>
              </td>

              <td>
                <button v-if="h.status === 'active'" class="btn btn-sm btn-danger" @click="stopParking(h.reservation_id)">
                  Release
                </button>

                <span v-else-if="h.status === 'completed'" class="badge bg-success px-3 py-2 fs-6">
                  Parked Out
                </span>

                <button v-else-if="h.status === 'reserved'" class="btn btn-sm btn-warning" @click="startParking(h.reservation_id)">
                 Start Parking ?
                </button>                 
              </td>
            </tr>

            <tr v-if="history.length === 0">
              <td colspan="5" class="text-center text-muted py-3">
                No recent history.
              </td>
            </tr>
          </tbody>
        </table>

      </div>
    </div>

  </div>
</template>

<script>
import axios from "axios";

export default {
  data() {
    return {
      history: []
    };
  },

  mounted() {
    this.loadHistory();
  },

  methods: {
    loadHistory() {
      axios.get("http://127.0.0.1:5000/api/user/history", {
        headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
      })
      .then(res => {
        this.history = res.data.history;
      })
      .catch(() => {
        alert("Failed to load history");
      });
    },

    format(t) {
      if (!t) return "--";
      return new Date(t).toLocaleString();
    },

    startParking(reservation_id) {
      if (!confirm("Start parking now? Your timer will begin.")) {
        return;
      }
      axios.post(
        "http://127.0.0.1:5000/api/park_spot",
        { reservation_id },
        { headers: { Authorization: `Bearer ${localStorage.getItem("token")}` } }
      )
      .then(res => {
        alert("Parking started!");
        this.loadHistory();  // refresh table
      })
      .catch(err => {
        alert(err.response?.data?.message || "Failed to start parking");
      });
    },
    stopParking(reservation_id){
      this.$router.push(`/dashboard/relaseparking/${reservation_id}`);
    }
  }
};
</script>

<style scoped>
body {
  background-color: #f5f7fb;
}

.section-title {
  background-color: #e3f2fd;
  padding: 10px 16px;
  border-radius: 10px;
  font-weight: 600;
  border: 1px solid #bbdefb;
}

.quick-btn {
  width: 100%;
  padding: 12px;
  border-radius: 10px;
  font-size: 1rem;
  font-weight: 600;
}
</style>
