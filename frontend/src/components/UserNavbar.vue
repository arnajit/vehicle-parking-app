<template>
  <!-- Top Navbar -->
    <nav class="navbar user-header">
        <div class="container-fluid">
            <span class="navbar-brand mb-0 h5"><strong>Welcome to {{fullname }} !</strong></span>

            <ul class="nav">
                <li class="nav-item"><a class="nav-link" href="#" @click.prevent="$router.push('/dashboard')">Home</a></li>
                <li class="nav-item"><a class="nav-link" href="#" @click.prevent="$router.push('/dashboard/user_summary')">Summary</a></li>
                <li class="nav-item"><a class="nav-link" @click="logout" href="#">Logout</a></li>
            </ul>

            <button class="edit-profile-btn"@click.prevent="goToProfile">Edit Profile</button>
        </div>
    </nav>
</template>


<script>
export default{
    data() {
        return {
            fullname: ""
        }
    },
    created() {
        this.fullname = this.fullname = localStorage.getItem("fullname") || "User";
        this.id = localStorage.getItem("usrid"); 
    },
    methods:{
        goToProfile() {
            this.$router.push(`/dashboard/user_profile/${this.id}`);
            
        },
        logout(){
            localStorage.removeItem("token")
            localStorage.removeItem("role")
            // this.$router.push("/login");
            window.location.href = "/login";
        },
        
    }
}
</script>
<style scoped>
/* Top User Navbar */
.user-header {
    background-color: #4caf50;
    color: #fff;
}

.user-header .nav-link {
    color: #f6fff6 !important;
    font-weight: 500;
}

.user-header .nav-link:hover {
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
