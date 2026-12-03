<template>
  <div v-if="token">

    <!-- SHOW ADMIN NAVBAR -->
    <AdminNavbar v-if="role === 'admin'" />

    <!-- SHOW USER NAVBAR -->
    <UserNavbar v-else-if="role === 'user'" />

    <!-- PAGE CONTENT -->
    <div class="mt-4">

      <!-- SHOW DASHBOARD ONLY ON /dashboard -->
      <div v-if="$route.path === '/dashboard'">

        <!-- USER DASHBOARD -->
        <div v-if="role === 'user'">
          <UserDashboard />
          

        <</div><!--this is end of user dash-->

        <!-- ADMIN DASHBOARD -->
        <div v-else-if="role === 'admin'">

          <!-- <h1>This is admin dash</h1> -->

          <!-- Main Content -->
          <div class="container my-4">

            <!-- Parking Lots heading -->
            <div class="d-flex justify-content-between align-items-center mb-3">
              <h4 class="mb-0">Parking Lots</h4>
            </div>

            <!-- Parking lots grid -->
            <div class="row g-4">
              <div class="col-md-4" 
                   v-for="lot in parking_lots" 
                   :key="lot.id">

                <div class="card lot-card shadow-sm">
                  <div class="card-body">

                    <div class="d-flex justify-content-between align-items-start">
                      <div>
                        <div class="lot-title">Parking #{{ lot.id }}</div>
                        <div class="lot-title">{{ lot.location }}</div>
                      </div>

                      <div class="lot-actions">
                        <a @click="$router.push(`/dashboard/editlot/${lot.id}`)" class="text-decoration-none text-primary" href="#">Edit</a>
                        <a @click.prevent="lot_delete(lot.id)" class="text-decoration-none text-danger" href="#">Delete</a>
                      </div>

                    </div>

                    <p class="mt-2 mb-2 occupancy-text">
                      <strong>Occupied:</strong>
                      {{ lot.occupied_spots }} / {{ Number(lot.reserved_spots) + Number(lot.available_spots) + Number(lot.occupied_spots) }} </p>

                    <!-- Spots -->
                    <div class="slot-grid">
                      <span class="slot"
                            v-for="spot in lot.spots"
                            :key="spot.spots_id"
                            :class="{
                              available: spot.status === 'A',
                              occupied: spot.status === 'O',
                              reserved: spot.status === 'R'
                            }"
                            @click="$router.push(`/dashboard/viewspot/${spot.spot_id}`)">
                        {{ spot.status }}
                      </span>
                    </div>

                  </div>
                </div>

              </div>
            </div>

            <!-- Add Lot Button -->
            <div class="text-center mt-4">
              <button @click="$router.push('/dashboard/addlot')"
                      class="btn btn-warning add-lot-btn">
                + Add Lot
              </button>
            </div>

          </div> <!-- container end -->

        </div> <!-- admin section end -->

      </div> <!-- dashboard route check end -->

      <!-- CHILD ROUTES LIKE AddLot appear here -->
      <RouterView />

    </div> <!-- mt-4 end -->

  </div> <!-- main token check end -->

  <div v-else>
    Please login
  </div>
</template>



<script>
import UserDashboard from "./UserDashboard.vue";
import UserNavbar from "./UserNavbar.vue"
import AdminNavbar from "./AdminNavbar.vue"

import axios from 'axios'
export default {

  components: {
    UserNavbar,
    AdminNavbar,
    UserDashboard
  },


  data() {
    return {
      token: "",
      role: "",
      userData:"",
      parking_lots : [] 
    };
  },

//   mounted() {
//     this.loadToken()
//     this.loadUser()
//   },

mounted() {
  setInterval(() => {
    if (this.token && this.role === "admin") {
      this.loadUser();   // reload parking lots every 4 seconds
    }
  }, 4000);
},

  created() {
    // loding the token and role
    this.token = localStorage.getItem("token");
    this.role = localStorage.getItem("role");

    if (this.token) {
      this.loadUser();
    }
  },

  methods: {
    loadToken() {
      const token = localStorage.getItem("token");
      if (token) {
        this.token = token;
      }
    },

    loadUser() {
            
            const response = axios.get("http://127.0.0.1:5000/api/dashboard", {
                headers: {
                    "Content-Type": "application/json",
                    "Access-Control-Allow-Origin": "*",
                    "Authorization": `Bearer ${this.token}` 
                }
            })
            response
            .then(res => {
                // console.log("Dash FULL API RESPONSE:", res.data);
                this.role = res.data.role;
                this.userData = res.data;

                if(this.role == "admin"){
                    this.parking_lots = res.data.parking_lots;
                }
            }).catch(err => this.error = err.response.data.message)
        
      },
        lot_delete(lotId) { //tried using the alerts
            console.log("Deleting lot:", lotId); // debug 
            if (!confirm("Are you sure you want to delete parking lot?")) {
            return;
            }

            axios.delete(`http://127.0.0.1:5000/api/delete_lot/${lotId}`, {
            headers: {
                "Authorization": `Bearer ${localStorage.getItem("token")}`
            }
            })
            .then((res) => {
            console.log("Delete success:", res.data);
            alert(res.data.message || "Parking lot deleted successfully");

            // remove from UI without reload
            this.parking_lots = this.parking_lots.filter(l => l.id !== lotId);
            })
            .catch((err) => {
            console.log("Delete failed:", err.response?.data || err);
            alert(err.response?.data?.message || "Failed to delete parking lot");
            });
        }
    }
  }
</script>

<style scoped>
body {
    background-color: #f5f7fb;
}

/*  “Admin Dashboard” */
.admin-header {
    background-color: #4caf50;  
    color: #fff;
}

.admin-header .nav-link {
    color: #f6fff6 !important;
    font-weight: 500;
}

.admin-header .nav-link:hover {
    text-decoration: underline;
}

.edit-profile-btn {
    background: rgba(255,255,255,0.15);
    color: #fff;
    border-radius: 20px;
    padding: 6px 14px;
    border: 1px solid rgba(255,255,255,0.4);
    font-size: 0.9rem;
}

.edit-profile-btn:hover {
    background: #ffffff;
    color: #4caf50;
}

/* Parking lot cards */
.lot-card {
    border-radius: 14px;
}

.lot-title {
    font-weight: 600;
}

.lot-actions a {
    font-size: 0.85rem;
    margin-left: 8px;
}

.occupancy-text {
    font-size: 0.9rem;
}

/* slot grid */
.slot-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
}

.slot {
    width: 32px;
    height: 32px;
    border-radius: 6px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.85rem;
    font-weight: 600;
}

.slot.available {
    background-color: #e8f5e9;
    color: #2e7d32;
    border: 1px solid #a5d6a7;
}

.slot.occupied {
    background-color: #ffebee;
    color: #c62828;
    border: 1px solid #ef9a9a;
}

.add-lot-btn {
    border-radius: 20px;
    padding-left: 24px;
    padding-right: 24px;
}

.slot.reserved {
    background: #fff3cd;
    border: 1px solid #ffeeba;
    color: #856404;
}
</style>