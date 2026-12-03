<template>
  <div class="container my-4">

    <!-- Title -->
    <h2 class="section-title text-center mb-4">Admin Summary</h2>

    <!-- Summary Card -->
    <div class="card shadow-sm p-4">

      <canvas id="adminSimpleChart" height="180"></canvas>

    </div>

  </div>
</template>

<script>
import axios from "axios"
import Chart from "chart.js/auto"

export default {
  data() {
    return {
      chart: null
    }
  },

  mounted() {
    this.loadSummary()
  },

  methods: {
    async loadSummary() {
      try {
        const token = localStorage.getItem("token")

        const res = await axios.get(
          "http://127.0.0.1:5000/api/admin_summary",
          { headers: { Authorization: "Bearer " + token } }
        )

        const data = res.data

        const ctx = document.getElementById("adminSimpleChart")

        // Minimal chart: 3 bars only
        this.chart = new Chart(ctx, {
          type: "bar",
          data: {
            labels: ["Parking Lots", "Total Spots", "Bookings"],
            datasets: [
              {
                label: "Count",
                data: [
                  data.total_lots,
                  data.total_spots,
                  data.total_bookings
                ],
                backgroundColor: ["#64b5f6", "#9575cd", "#4db6ac"]
              }
            ]
          }
        })

      } catch (err) {
        console.error("Summary load failed:", err)
      }
    },

    async downloadCsv() {
      const token = localStorage.getItem("token")

      // Start generating CSV
      const res = await axios.get(
        "http://127.0.0.1:5000/api/admin_export_csv",
        { headers: { Authorization: "Bearer " + token } }
      )

      const taskId = res.data.task_id

      let ready = false

      // Polling every 2 seconds
      while (!ready) {
        try {
          const file = await axios.get(
            `http://127.0.0.1:5000/api/csv_result/${taskId}`
          )

          if (file.status === 200) {
            window.location.href = `http://127.0.0.1:5000/api/csv_result/${taskId}`
            ready = true
          }
        } catch (_) {}

        await new Promise(r => setTimeout(r, 2000))
      }
    }
  }
}
</script>

<style scoped>
.section-title {
  background: #e3f2fd;
  padding: 10px;
  border-radius: 10px;
  border: 1px solid #bbdefb;
  font-weight: 600;
  font-size: 1.25rem;
}

.card {
  border-radius: 16px;
}
.btn-success {
  border-radius: 10px;
  font-weight: 600;
}
</style>
