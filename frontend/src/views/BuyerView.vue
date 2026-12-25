<script setup>
import { ref, onMounted } from 'vue';
import api from '../api';

const properties = ref([]);
const aiQuery = ref('');
const aiMatches = ref([]);
const matching = ref(false);
const inquiry = ref({ agent: 1, property: null, buyer_name: '', buyer_email: '', inquiry_text: '' });

onMounted(async () => {
  const res = await api.get('properties/');
  properties.value = res.data;
});

const runAiMatch = async () => {
  if (!aiQuery.value.trim()) return;
  matching.value = true;
  try {
    const res = await api.post('ai/match/', { query: aiQuery.value });
    aiMatches.value = res.data;
  } finally {
    matching.value = false;
  }
};

const getPropertyTitle = (id) => {
  const found = properties.value.find((p) => p.id === id);
  return found ? found.title : `Property #${id}`;
};

const sendInquiry = async (propId) => {
  inquiry.value.property = propId;
  await api.post('leads/', inquiry.value);
  alert('Inquiry sent!');
  inquiry.value = { agent: 1, property: null, buyer_name: '', buyer_email: '', inquiry_text: '' };
};
</script>

<template>
  <h2 class="mb-3">Buyer Portal</h2>

  <!-- AI Property Matcher -->
  <div class="card p-3 mb-4 bg-light border-primary">
    <h5 class="text-primary">AI Property Matcher (Free Groq AI)</h5>
    <form @submit.prevent="runAiMatch" class="d-flex gap-2 mt-2">
      <input
        v-model="aiQuery"
        class="form-control"
        placeholder="e.g. 3 BHK near metro with parking under 85L"
      />
      <button class="btn btn-primary" :disabled="matching">
        {{ matching ? 'Matching...' : 'Find Matches' }}
      </button>
    </form>

    <div v-if="aiMatches.length" class="mt-3">
      <h6>Top AI Recommendations:</h6>
      <ul class="list-group">
        <li v-for="m in aiMatches" :key="m.id" class="list-group-item">
          <strong>{{ getPropertyTitle(m.id) }}:</strong> {{ m.reason }}
        </li>
      </ul>
    </div>
  </div>

  <!-- All Listings -->
  <div v-for="prop in properties" :key="prop.id" class="card mb-3 p-3 shadow-sm">
    <h5>{{ prop.title }} — ₹{{ prop.price }}</h5>
    <p class="text-muted mb-2">{{ prop.location }} • {{ prop.bedrooms }} BHK • {{ prop.amenities }}</p>
    <p>{{ prop.description }}</p>
    <form @submit.prevent="sendInquiry(prop.id)" class="row g-2">
      <div class="col-md-4"><input v-model="inquiry.buyer_name" class="form-control form-control-sm" placeholder="Your Name" required /></div>
      <div class="col-md-4"><input v-model="inquiry.buyer_email" type="email" class="form-control form-control-sm" placeholder="Email" required /></div>
      <div class="col-md-4"><input v-model="inquiry.inquiry_text" class="form-control form-control-sm" placeholder="Message to agent" required /></div>
      <div class="col-12"><button class="btn btn-primary btn-sm">Send Inquiry</button></div>
    </form>
  </div>
</template>