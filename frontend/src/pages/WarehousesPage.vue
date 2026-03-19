<script setup lang="ts">
import { onMounted, ref, watch, computed } from 'vue'
import type { ColumnDef, SortingState } from '@tanstack/vue-table'
import { useWarehousesStore } from '../stores/warehouses'
import WarehouseCreateModal from '../components/WarehouseCreateModal.vue'
import type { Warehouse } from '../types'

const store = useWarehousesStore()

const sorting = ref<SortingState>([])
const searchInput = ref(store.search)

const pageSizeOptions = [
  { label: '10', value: 10 },
  { label: '20', value: 20 },
  { label: '50', value: 50 },
  { label: '100', value: 100 },
]

const currentPage = computed({
  get: () => store.page,
  set: (val: number) => store.setPage(val),
})

const columns: ColumnDef<Warehouse, unknown>[] = [
  { accessorKey: 'id', header: 'ID' },
  { accessorKey: 'name', header: 'Название' },
  {
    accessorKey: 'location',
    header: 'Адрес',
    cell: ({ row }) => row.original.location ?? '—',
  },
]

let searchTimer: ReturnType<typeof setTimeout> | null = null
function onSearchInput(value: string | number) {
  searchInput.value = String(value)
  if (searchTimer) clearTimeout(searchTimer)
  searchTimer = setTimeout(() => {
    store.setSearch(String(value))
  }, 300)
}

watch(sorting, (newVal) => {
  if (newVal.length === 0) {
    store.setSort('')
  } else {
    const { id, desc } = newVal[0]
    store.setSort(`${id}:${desc ? 'desc' : 'asc'}`)
  }
})

onMounted(() => {
  store.fetchItems()
})
</script>

<template>
  <div>
    <h2 class="text-2xl font-bold mb-6">Склады</h2>

    <div class="flex items-center justify-between mb-4">
      <UInput
        :model-value="searchInput"
        placeholder="Поиск..."
        icon="i-lucide-search"
        class="w-80"
        @update:model-value="onSearchInput"
      />
      <WarehouseCreateModal />
    </div>

    <UTable
      :data="store.items"
      :columns="columns"
      :loading="store.loading"
      v-model:sorting="sorting"
      :sorting-options="{ manualSorting: true }"
    />

    <div class="flex items-center justify-between mt-4">
      <div class="flex items-center gap-2">
        <span class="text-sm text-(--ui-text-muted)">На странице:</span>
        <USelect
          :model-value="store.size"
          :items="pageSizeOptions"
          value-key="value"
          class="w-20"
          @update:model-value="(v: number) => store.setSize(v)"
        />
      </div>
      <UPagination
        v-model:page="currentPage"
        :total="store.total"
        :items-per-page="store.size"
        :sibling-count="1"
        show-edges
      />
    </div>
  </div>
</template>
