<script setup lang="ts">
const navItems = [[
  { label: 'Товары', icon: 'i-lucide-package', to: '/products' },
  { label: 'Склады', icon: 'i-lucide-warehouse', to: '/warehouses' },
  { label: 'Операции', icon: 'i-lucide-arrow-right-left', to: '/operations' },
  { label: 'История', icon: 'i-lucide-clock', to: '/history' },
]]
</script>

<template>
  <div class="min-h-screen bg-(--ui-bg)">
    <header class="border-b border-(--ui-border) bg-(--ui-bg) sticky top-0 z-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex items-center h-16 gap-8">
          <h1 class="text-xl font-bold text-(--ui-text-highlighted) whitespace-nowrap">
            Race Warehouse
          </h1>
          <UNavigationMenu :items="navItems" orientation="horizontal" highlight />
        </div>
      </div>
    </header>
    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <RouterView />
    </main>
  </div>
</template>
