    import {createWebHistory, createRouter} from "vue-router";
    import LandingPage from "./components/LandingPage.vue";
    import LoginPage from "./components/LoginPage.vue";
    import RegisterPage from "./components/RegisterPage.vue";
    import Dashboard from "./components/Dashboard.vue";
    import AddLot from "./components/AddLot.vue";
    import EditLot from "./components/EditLot.vue";
    import ViewSpot from "./components/ViewSpot.vue";
    import AdminUser from "./components/AdminUser.vue";
    import SearchParking from "./components/SearchParking.vue";
    import BookParking from "./components/BookParking.vue";
    import RelaseParking from "./components/RelaseParking.vue";
    import UserSummary from "./components/UserSummary.vue";
    import AdminSummary from "./components/AdminSummary.vue";
    import AdminSeach from "./components/AdminSearch.vue";
    import UserEditProfile from "./components/UserEditProfile.vue";
    import ParkingRules from "./components/ParkingRules.vue";
    import HelpSupport from "./components/HelpSupport.vue";

    HelpSupport
    // import TloginPage from "./components/TloginPage.vue";

    const routes = [
        { path: "/", component: LandingPage},
        { path: "/login", component: LoginPage},
        // { path: "/tlogin", component: TloginPage},
        { path: "/register", component: RegisterPage},
        // { path: "/dashboard", component: Dashboard},
        {path:"/help", component: HelpSupport}  ,
        
        { path: "/dashboard", component: Dashboard, 
            children: [{path: "addlot",component: AddLot, meta: { requiresAdmin: true }},
                {path:"editlot/:id", component: EditLot, meta: { requiresAdmin: true }},
                {path: "viewspot/:id", component: ViewSpot, meta:{requiresAdmin:true}},
                {path: "admin_user", component: AdminUser, meta:{requiresAdmin:true}},
                {path:"admin_summary", component: AdminSummary, meta: { requiresAdmin: true }},
                {path:"admin_search", component: AdminSeach, meta: { requiresAdmin: true }},
                {path:"searchparking", component: SearchParking, meta: { requiresUser: true }},
                {path:"bookparking/:lotId", component: BookParking, meta: { requiresUser: true }},
                {path:"relaseparking/:reservation_id", component: RelaseParking, meta: { requiresUser: true }},
                {path:"user_summary", component: UserSummary, meta: { requiresUser: true }},
                {path:"user_profile/:id", component: UserEditProfile, meta: { requiresUser: true }},
                {path:"parkingrules/", component: ParkingRules},
                {path:"help/", component: HelpSupport}    
                
        ]
    }

    //     { path: "/user", components: [
    //         { path: "", component: User},
    //         { path: "request/:cardname", component: RequestCard},
    //         { path: "view/:cardname", component: ViewCard}
    //         ],
    //     } 
    ]
    export const router = createRouter({
        history: createWebHistory(),
        routes // -- routes: routes
    })