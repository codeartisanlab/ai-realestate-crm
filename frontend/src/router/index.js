import { createRouter, createWebHistory } from 'vue-router';
import HomeView from '../views/HomeView.vue';
import AuthView from '../views/AuthView.vue';
import BuyerView from '../views/BuyerView.vue';
import AgentView from '../views/AgentView.vue';

const routes = [
  { path: '/', component: HomeView },
  { path: '/login', component: AuthView },
  { path: '/buyer', component: BuyerView },
  { path: '/agent', component: AgentView },
];

export default createRouter({
  history: createWebHistory(),
  routes,
});