<template>
  <div class="container my-4">

    <!-- TITLE -->
    <div class="section-title mb-4 text-center">
      Parking Usage Summary
    </div>

    <!-- SUMMARY CARD -->
    <div class="card shadow-sm p-4 text-center">
    
      <canvas id="parkingChart" height="200"></canvas>

      <button class="btn btn-success mt-4 px-4 py-2"
        @click="downloadCsv">
        Download Completed Parking Report
      </button>

    </div>

  </div>
</template>

<script>
import axios from "axios";
import Chart from "chart.js/auto";

export default {
  data() {
    return {
      chart: null,
    };
  },

  mounted() {
    this.loadSummaryChart();
  },

  methods: {
    async loadSummaryChart() {
      try {
        const token = localStorage.getItem("token");

        // GET summary values from backend
        const res = await axios.get("http://127.0.0.1:5000/api/user_summary", {
          headers: { Authorization: "Bearer " + token }
        });

        const { reserved, active, completed } = res.data;

        const ctx = document.getElementById("parkingChart");

        this.chart = new Chart(ctx, {
          type: "bar",
          data: {
            labels: ["Reserved", "Active", "Completed"],
            datasets: [
              {
                data: [reserved, active, completed],
                backgroundColor: [
                    "#42A5F5",  // Reserved - Blue
                    "#FF9800",  // Active - Orange
                    "#4CAF50"   // Completed - Green
                    ],
                borderWidth: 1
              }
            ]
          }
        });

      } catch (error) {
        console.error("Error loading summary ch art:", error);
      }
    },

    async downloadCsv() {
      const token = localStorage.getItem("token");

      // Trigger Celery Task
      const start = await axios.get("http://127.0.0.1:5000/export_csv_user", {
        headers: { Authorization: "Bearer " + token }
      });

      const taskId = start.data.task_id;

      // Poll until file ready
      let done = false;
      while (!done) {
        try {
          const result = await axios.get(
            `http://127.0.0.1:5000/api/csv_result/${taskId}`
          );

          if (result.status === 200) {
            // file download
            alert("File ready for Download !")
            window.location.href = `http://127.0.0.1:5000/api/csv_result/${taskId}`;
            done = true;
          }
        } catch (err) {
          //task still running
        }

        await new Promise(r => setTimeout(r, 2000)); // wait 2 seconds
      }
    }
  }
};
</script>

<style scoped>
.section-title {
  background-color: #e3f2fd;
  padding: 10px 16px;
  border-radius: 10px;
  font-weight: 600;
  border: 1px solid #bbdefb;
  font-size: 1.3rem;
}

.card {
  border-radius: 20px;
}

.btn-success {
  font-weight: 600;
  border-radius: 10px;
  font-size: 1rem;
}
</style>
