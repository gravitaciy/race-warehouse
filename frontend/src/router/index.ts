import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      redirect: '/products',
    },
    {
      path: '/products',
      name: 'products',
      component: () => import('../pages/ProductsPage.vue'),
    },
    {
      path: '/warehouses',
      name: 'warehouses',
      component: () => import('../pages/WarehousesPage.vue'),
    },
    {
      path: '/operations',
      name: 'operations',
      component: () => import('../pages/OperationsPage.vue'),
    },
    {
      path: '/history',
      name: 'history',
      component: () => import('../pages/HistoryPage.vue'),
    },
  ],
})

export default router
