<template>
  <div class="container my-4">

    <!-- PAGE TITLE -->
    <div class="section-title mb-3 text-center">
      Admin — Search Parking Lots
    </div>

    <!-- SEARCH BOX -->
    <div class="d-flex justify-content-center mb-3">
      <input
        v-model="query"
        type="text"
        class="form-control search-box text-center"
        placeholder="Search by location / pincode / address"
        @keyup.enter="searchLots"
      />
    </div>

    <!-- SEARCH BUTTON -->
    <div class="text-center mb-4">
      <button class="btn btn-primary px-4" @click="searchLots">
        Search
      </button>
    </div>

    <!-- RESULTS -->
    <div v-if="results.length > 0" class="card shadow-sm">
      <div class="card-body">

        <div class="section-title mb-3 text-center">
          Search Results for "{{ query }}"
        </div>

        <table class="table table-bordered align-middle">
          <thead class="table-light">
            <tr>
              <th>ID</th>
              <th>Location</th>
              <th>Address</th>
              <th>Pincode</th>
              <th>Total Spots</th>
              <th>Available Spots</th>
              <th>Price (₹/hr)</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="lot in results" :key="lot.id">
              <td>{{ lot.id }}</td>
              <td>{{ lot.location }}</td>
              <td>{{ lot.address }}</td>
              <td>{{ lot.pincode }}</td>
              <td>{{ lot.max_spots }}</td>
              <td>
                <span class="badge bg-success px-3 py-2">
                  {{ lot.available_spots }}
                </span>
              </td>
              <td>{{ lot.price }}</td>

            </tr>
          </tbody>
        </table>

      </div>
    </div>

    <!-- NO RESULTS -->
    <div v-if="searched && results.length === 0" class="text-center text-muted mt-4">
      No parking lots found.
    </div>

  </div>
</template>

<script>
import axios from "axios";

export default {
  data() {
    return {
      query: "",
      results: [],
      searched: false
    };
  },

  methods: {
    searchLots() {
      if (!this.query.trim()) {
        alert("Please enter a search value");
        return;
      }

      axios.get(`http://127.0.0.1:5000/api/admin/search_lots?query=${this.query}`, {
        headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
      })
      .then(res => {
        this.results = res.data.results;
        this.searched = true;
      })
      .catch(err => {
        console.error(err);
        alert("Search failed");
      });
    },


    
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
}

.search-box {
  max-width: 450px;
  padding: 10px;
  border-radius: 14px;
}

.btn-edit {
  background-color: #81d4fa;
  border: 1px solid #4fc3f7;
  color: #01579b;
  font-weight: 600;
}

.btn-delete {
  background-color: #ef9a9a;
  border: 1px solid #e57373;
  color: #b71c1c;
  font-weight: 600;
}
</style>
