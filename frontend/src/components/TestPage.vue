<template>

  <div>
    <h1>v-if / v-else Example</h1>
    <h2>Hello, {{username}}</h2>

    <input type="text" v-model="username" placeholder="Enter your name">

    <!-- If name is typed -->
    <p v-if="username =='Rohan' ">
      Hello, {{ username }}! 👋
    </p>

    <!-- If input is empty -->
    <p v-else>
      Please type your correct name above...
    </p>

  </div>

</template>
<script>
export default {
  data() {
    return {
      username: "Rohan",   // stored variable
      age: 30              // another variable
    }
  }
}
</script>