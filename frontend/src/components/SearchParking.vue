<template>
  <div class="container my-4">

    <!-- PAGE TITLE -->
    <div class="section-title mb-3 text-center">
      Search Parking @ location / pin code
    </div>

    <!-- SEARCH BOX -->
    <div class="d-flex justify-content-center mb-4">
      <input 
        v-model="query"
        type="text" 
        class="form-control search-box text-center"
        placeholder="Dadar Road"
        @keyup.enter="searchLots"
      />
    </div>

    <!-- SEARCH BUTTON -->
    <div class="text-center mb-4">
      <button class="btn btn-primary px-4" @click="searchLots">
        Search
      </button>
      <button class="btn btn-danger" style="margin-left: 10px;"  @click="$router.back()">Close</button>
    </div>

    <!-- RESULTS TITLE -->
    <div v-if="results.length > 0" class="section-title mb-3 text-center">
      Parking Lots @ {{ query }}
    </div>

    <!-- RESULTS TABLE -->
    <div v-if="results.length > 0" class="card shadow-sm">
      <div class="card-body">

        <table class="table table-bordered align-middle">
          <thead class="table-light">
            <tr>
              <th>ID</th>
              <th>Location</th>
              <th>Address</th>
              <th>Pin Code</th>
              <th>Availability</th>
              <th>Price (per Hr)</th>
              <th>Action</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="lot in results" :key="lot.id">
              <td>{{ lot.id }}</td>
              <td>{{ lot.location }}</td>
              <td>{{ lot.address }}</td>
              <td>{{ lot.pincode }}</td>
             
              <td>
                <span class="badge bg-primary px-3 py-2">
                  {{ lot.available_spots }}
                </span>
              </td>
               <td>{{ lot.price }}</td>
              <td>
                <button class="btn btn-sm btn-book" @click="bookParking(lot.id)">
                  Book
                </button>
              </td>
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
        alert("Please enter a location or pin");
        return;
      }

      axios.get(`http://127.0.0.1:5000/api/search_lots?query=${this.query}`, {
        headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
      })
      .then(res => {
        console.log(res.data);
        this.results = res.data.results;
        this.searched = true;
      })
      .catch(() => {
        alert("Search failed");
      });
    },

    bookParking(lotId) {
    console.log(lotId)
    this.$router.push(`/dashboard/bookparking/${lotId}`)
    }
  }
};
</script>

<style scoped>
body {
  background-color: #f5f7fb;
}

/* Reuse your existing style */
.section-title {
  background-color: #e3f2fd;
  padding: 10px 16px;
  border-radius: 10px;
  font-weight: 600;
  border: 1px solid #bbdefb;
}

/* Search box style */
.search-box {
  max-width: 350px;
  padding: 10px;
  border-radius: 14px;
}

/* Book button */
.btn-book {
  background-color: #90caf9;
  border: 1px solid #64b5f6;
  color: #0d47a1;
  padding: 4px 12px;
  border-radius: 10px;
  font-weight: 600;
}
</style>
