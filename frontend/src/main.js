import { createApp } from 'vue'
// import './style.css'
import './myStyle.css'
import './global.css'
import App from './App.vue'
import { router } from "./routes.js"
router.beforeEach((to, from, next) => {
  const role = localStorage.getItem("role");
  const token = localStorage.getItem("token");

  // block dashboard pages if not logged in
  if (to.path.startsWith("/dashboard") && !token) {
    return next("/login");
  }

  // ADMIN-ONLY page protection
  if (to.meta.requiresAdmin && role !== "admin") {
    alert("You are not allowed to access this page.");
    return next("/dashboard");
  }
 // USER-ONLY page protection
  if (to.meta.requiresUser && role !== "user") {
    alert("You are not allowed to access this page.");
    return next("/dashboard");
  }

  next();
});


createApp(App).use(router).mount('#app')
