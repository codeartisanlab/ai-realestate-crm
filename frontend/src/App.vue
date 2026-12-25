<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import api from './api';

const router = useRouter();
const user = ref(null);

const loadUser = async () => {
  if (!localStorage.getItem('access_token')) return;
  try {
    const res = await api.get('me/');
    user.value = res.data;
  } catch {
    localStorage.removeItem('access_token');
  }
};

const logout = () => {
  localStorage.removeItem('access_token');
  user.value = null;
  router.push('/login');
};

onMounted(loadUser);
</script>

<template>
  <nav class="navbar navbar-expand-lg navbar-dark bg-dark px-4">
    <router-link class="navbar-brand fw-bold" to="/">PropAI CRM</router-link>
    <div class="ms-auto d-flex gap-2">
      <router-link class="btn btn-outline-light btn-sm" to="/">Home</router-link>
      <router-link v-if="!user" class="btn btn-primary btn-sm" to="/login">Login / Register</router-link>
      <template v-else>
        <router-link v-if="user.role === 'buyer'" class="btn btn-info btn-sm" to="/buyer">Buyer Panel</router-link>
        <router-link v-if="user.role === 'agent'" class="btn btn-warning btn-sm" to="/agent">Agent Panel</router-link>
        <button @click="logout" class="btn btn-danger btn-sm">Logout</button>
      </template>
    </div>
  </nav>
  <div class="container py-4">
    <router-view @auth-success="loadUser" />
  </div>
</template>