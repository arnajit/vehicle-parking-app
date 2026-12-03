    <template>
    <!-- Top Admin Bar -->
        <nav class="navbar admin-header">
            <div class="container-fluid">
                <span class="navbar-brand mb-0 h5"><strong>Welcome, {{ adminName }}</strong></span>

                <ul class="nav">
                    <li class="nav-item">
                        <a href="#" class="nav-link" @click.prevent="$router.push('/dashboard')">Home</a>

                    </li>
                    <li class="nav-item">
                        <a href="#" class="nav-link" @click.prevent="$router.push('/dashboard/admin_user')">Users</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="#" @click.prevent="$router.push('/dashboard/admin_search')">Search</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="#" @click.prevent="$router.push('/dashboard/admin_summary')">Summary</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" @click="logout" href="#">Logout</a>
                    </li>
                </ul>

            </div>
        </nav>
    </template>


    <script>
    import { loadRouteLocation } from "vue-router";

    export default{
    data() {
        return {
            adminName: ""
        }
    },
    mounted() {
        this.adminName = localStorage.getItem("fullname") || "Admin User";
    },
        methods:{
            logout(){
                // remove  token nd role
                localStorage.removeItem("token");
                localStorage.removeItem("role");
                localStorage.removeItem("fullname");
                // this.$router.push("/login");
                window.location.href = "/login"; //full reloads 

            }
        }
    }
    </script>

    <style scoped>
    /* Top Admin Bar */
    .admin-header {
        background-color: #4caf50;   /* green */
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

    </style>