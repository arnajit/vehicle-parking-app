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
                // console.log("login api res:");
                this.token = res.data.access_token
                localStorage.setItem("token", res.data.access_token)
                this.$router.push('/dashboard')
            }).catch(err => this.error = err.response.data.message)
        }                  
    }
}
</script>

<template>
    <div id="main">
        <div id="canvas">
            <div id="form-body">
                <h1>Login Form</h1>
                <p class="err" v-if="error">{{ error }}</p>
                <!-- <form> -->
                <form @submit.prevent="loginUser">
                <div class="mb-3">
                    <label for="Input1" class="form-label">Registered Email ID</label>
                    <input type="text" class="form-control" id="Input1" v-model="formData.email">
                </div>
                <div class="mb-3">
                    <label for="Input2" class="form-label">Password</label>
                    <input type="password" class="form-control" id="Input2" v-model="formData.password" >
                </div>
                <div style="text-align: center;">
                <!-- <button @click="loginUser" class = "btn btn-primary">Login </button><br> -->
                <input type="submit" class="btn btn-primary" value="Login"> <br>
                Are you a new user? <a href="/register">Register</a>
               </div>
               </form>
               <!-- <button @click="logoutUser" class = "btn btn-danger">Logout </button><br> -->
            </div>
        </div>
    </div>
</template>

<style>
#form-body{
        height: 337px;
    }
    .err{
        color: red;
    }
</style>