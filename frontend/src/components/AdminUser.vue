<template>
  <div class="container mt-4">

 
    <div class="card shadow-sm p-4 lot-card">

      <h5 class="lot-title mb-3">List of Registered Users</h5>

      <table class="table table-hover table-bordered text-center align-middle">
        <thead class="table-success">
          <tr>
            <th>ID</th>
            <th>Email</th>
            <th>Full Name</th>
            <th>Address</th>
            <th>Pincode</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="u in users" :key="u.id">
            <td>{{ u.id }}</td>
            <td>{{ u.email }}</td>
            <td>{{ u.fullname }}</td>
            <td>{{ u.address }}</td>
            <td>{{ u.pincode }}</td>
          </tr>
        </tbody>

      </table>

      <div v-if="users.length === 0" class="text-center text-muted my-3">
        No registered users yet.
      </div>

    </div>
  </div>
</template>

<script>
import axios from "axios";

export default {
  data() {
    return {
      users: []
    };
  },

  mounted() {
    this.loadUsers();
  },

  methods: {
    loadUsers() {
      axios.get("http://127.0.0.1:5000/api/all_users", {
        headers: {
          Authorization: `Bearer ${localStorage.getItem("token")}`
        }
      })
      .then(res => {
        this.users = res.data.users;  // because backend returns { total_users, users }
      })
      .catch(err => {
        console.error(err);
        alert("Unable to load user list");
      });
    }
  }
};
</script>

<style scoped>
body {
  background-color: #f5f7fb;
}

/* Top Green Header */
.admin-header {
  background-color: #4caf50;
  color: #fff;
}

.admin-header h4 {
  font-weight: 600;
}

.edit-profile-btn {
  background: rgba(255, 255, 255, 0.18);
  color: #fff;
  border-radius: 20px;
  padding: 6px 14px;
  border: 1px solid rgba(255, 255, 255, 0.4);
  font-size: 0.9rem;
}

.edit-profile-btn:hover {
  background: #fff;
  color: #4caf50;
}

.lot-card {
  border-radius: 14px;
}

.lot-title {
  font-weight: 600;
}

/* Table styling */
table th {
  font-weight: 600;
}

table td {
  background-color: #ffffff;
}
</style>
