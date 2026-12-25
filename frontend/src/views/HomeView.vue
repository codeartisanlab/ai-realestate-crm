<script setup>
import { ref, onMounted } from 'vue';
import api from '../api';

const properties = ref([]);
onMounted(async () => {
  const res = await api.get('properties/');
  properties.value = res.data;
});
</script>

<template>
  <div class="bg-dark text-white p-5 rounded-3 mb-4 text-center">
    <h1 class="display-5 fw-bold">Find Your Dream Home with Free AI</h1>
    <p class="lead">Smart property matching and instant agent connections.</p>
    <router-link to="/login" class="btn btn-primary btn-lg mt-2">Get Started</router-link>
  </div>

  <h3 class="mb-3">Featured Listings</h3>
  <div class="row">
    <div v-for="prop in properties" :key="prop.id" class="col-md-4 mb-4">
      <div class="card h-100 shadow-sm">
        <div class="card-body">
          <h5 class="card-title">{{ prop.title }}</h5>
          <h6 class="text-primary">₹{{ prop.price }}</h6>
          <p class="card-text small text-muted">{{ prop.location }} • {{ prop.bedrooms }} BHK</p>
          <p class="card-text">{{ prop.description }}</p>
        </div>
      </div>
    </div>
  </div>
</template>