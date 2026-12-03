<script>
import axios from 'axios'
export default{
    data(){
        return {
            formData:{
                email:"", 
                password:"",
            },
            token : "",
            error: ""
        }
    },
    methods:{
        loginUser(){
            // event.preventDefault()
            // console.log(`Username: ${this.formData.username}, Password: ${this.formData.password}`)
            const response = axios.post("http://127.0.0.1:5000/api/login", JSON.stringify(this.formData), {
                headers: {
                    "Content-Type": "application/json",
                    "Access-Control-Allow-Origin": "*"
                    
                }
            })
            response
            .then(res => {
                // console.log(res.data)
                this.token = res.data.access_token
                localStorage.setItem("token", res.data.access_token)
                localStorage.setItem("role", res.data.role)
                localStorage.setItem("fullname", res.data.fullname)
                localStorage.setItem("usrid", res.data.usrid)
                this.$router.push('/dashboard')
            }).catch(err => this.error = err.response.data.message)
        }                  
    }
}
</script>

<template>
     <div class="overlay"></div>

    <div class="container login-wrapper d-flex align-items-center justify-content-center" style="min-height: 100vh;">
        <div class="card shadow p-4" style="width: 100%; max-width: 420px; border-radius: 12px;">

            <h3 class="text-center mb-4 fw-bold">Login to Parking System</h3>

            <!-- Nice parking illustration -->
            <div class="text-center mb-3">
                <img src="/parkicon.png" style="max-width: 140px; opacity: 0.95;">
            


            </div>
            <p class="err" v-if="error">{{ error }}</p>
            <!-- <form> -->
            <form @submit.prevent="loginUser">
                <div class="mb-3">
                    <label class="form-label">Registered Email ID</label>
                    <input type="text" class="form-control" placeholder="you@example.com" v-model="formData.email" required>
                </div>

                <div class="mb-3">
                    <label class="form-label">Password</label>
                    <input type="password" class="form-control" placeholder="Enter password" v-model="formData.password" required>
                </div>

                <div class="d-flex justify-content-between mb-3">
                    <!-- <div>
                        <input type="checkbox" id="remember">
                        <label for="remember">Remember me</label>
                    </div> -->
                    <a href="#" class="small" @click="$router.push(`/help`)">Forgot?</a>
                </div>

                <input type="submit" class="btn btn-primary w-100 mb-2" value="Login">

                <div class="text-center mt-2">
                    <small class="text-muted">
                        New user? 
                        <RouterLink to="/register" class="fw-semibold"> Register</RouterLink>
                    </small>
                </div>

            </form>
        </div>
    </div>
</template>

<style scoped>
body {
            background: url("https://images.unsplash.com/photo-1517142089942-ba376ce32a0a") center/cover no-repeat;
            position: relative;
        }
        /* dark overlay so card is more readable */
        .overlay {
            position: absolute;
            top: 0;
            left: 0;
            height: 100%;
            width: 100%;
            background: rgba(0,0,0,0.45);
        }
        .login-wrapper {
            position: relative;
            z-index: 2;
        }
 .err{
        color: red;
    }
</style>