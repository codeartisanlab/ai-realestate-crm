<script setup>
import { ref, onMounted } from 'vue';
import api from '../api';

const leads = ref([]);
const generating = ref(false);
const newProp = ref({ agent: 1, title: '', location: '', price: '', bedrooms: 2, amenities: '', description: '' });

const loadData = async () => {
  const res = await api.get('leads/');
  leads.value = res.data;
};

const generateDescription = async () => {
  if (!newProp.value.title || !newProp.value.location) {
    alert('Enter Title and Location first.');
    return;
  }
  generating.value = true;
  try {
    const res = await api.post('ai/describe/', newProp.value);
    newProp.value.description = res.data.description;
  } finally {
    generating.value = false;
  }
};

const addProperty = async () => {
  await api.post('properties/', newProp.value);
  alert('Property published!');
  newProp.value = { agent: 1, title: '', location: '', price: '', bedrooms: 2, amenities: '', description: '' };
};

onMounted(loadData);
</script>

<template>
  <h2 class="mb-3">Agent Dashboard</h2>
  <div class="card p-3 mb-4 shadow-sm">
    <h5>Add New Listing</h5>
    <form @submit.prevent="addProperty" class="row g-2">
      <div class="col-md-6"><input v-model="newProp.title" class="form-control" placeholder="Title" required /></div>
      <div class="col-md-6"><input v-model="newProp.location" class="form-control" placeholder="Location" required /></div>
      <div class="col-md-4"><input v-model="newProp.price" type="number" class="form-control" placeholder="Price" required /></div>
      <div class="col-md-4"><input v-model="newProp.bedrooms" type="number" class="form-control" placeholder="Bedrooms" required /></div>
      <div class="col-md-4"><input v-model="newProp.amenities" class="form-control" placeholder="Amenities" required /></div>
      <div class="col-12">
        <div class="d-flex justify-content-between align-items-center mb-1">
          <label class="form-label mb-0">Description</label>
          <button type="button" @click="generateDescription" class="btn btn-outline-primary btn-sm" :disabled="generating">
            {{ generating ? 'Generating...' : '✨ Generate with AI' }}
          </button>
        </div>
        <textarea v-model="newProp.description" class="form-control" rows="3" placeholder="Description"></textarea>
      </div>
      <div class="col-12"><button class="btn btn-success">Publish Property</button></div>
    </form>
  </div>

  <h5>Incoming Leads ({{ leads.length }})</h5>
  <div v-for="lead in leads" :key="lead.id" class="card p-3 mb-2 shadow-sm">
    <div class="d-flex justify-content-between">
      <strong>{{ lead.buyer_name }} ({{ lead.buyer_email }})</strong>
      <span class="badge bg-secondary">{{ lead.ai_score || 'Unscored' }}</span>
    </div>
    <p class="mb-1">{{ lead.inquiry_text }}</p>
    <small v-if="lead.ai_summary" class="text-muted">AI Summary: {{ lead.ai_summary }}</small>
  </div>
</template>