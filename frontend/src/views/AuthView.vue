<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import api from '../api';

const emit = defineEmits(['auth-success']);
const router = useRouter();
const isLogin = ref(true);
const form = ref({ username: '', password: '', role: 'buyer' });

const submitAuth = async () => {
  if (isLogin.value) {
    const res = await api.post('login/', { username: form.value.username, password: form.value.password });
    localStorage.setItem('access_token', res.data.access);
    const me = await api.get('me/');
    emit('auth-success');
    router.push(me.data.role === 'agent' ? '/agent' : '/buyer');
  } else {
    await api.post('register/', form.value);
    alert('Registered! Please log in.');
    isLogin.value = true;
  }
};
</script>

<template>
  <div class="row justify-content-center">
    <div class="col-md-5 card p-4 shadow-sm">
      <h3 class="mb-3">{{ isLogin ? 'Login' : 'Register' }}</h3>
      <form @submit.prevent="submitAuth" class="d-flex flex-column gap-3">
        <input v-model="form.username" class="form-control" placeholder="Username" required />
        <input v-model="form.password" type="password" class="form-control" placeholder="Password" required />
        <select v-if="!isLogin" v-model="form.role" class="form-select">
          <option value="buyer">Buyer</option>
          <option value="agent">Real Estate Agent</option>
        </select>
        <button type="submit" class="btn btn-primary">{{ isLogin ? 'Login' : 'Create Account' }}</button>
      </form>
      <button @click="isLogin = !isLogin" class="btn btn-link mt-2">
        {{ isLogin ? 'Need an account? Register' : 'Already have an account? Login' }}
      </button>
    </div>
  </div>
</template>