<script setup lang="ts">
import { onMounted, ref, watch, computed } from 'vue'
import type { ColumnDef, SortingState } from '@tanstack/vue-table'
import { useHistoryStore } from '../stores/history'
import type { Movement, MovementType } from '../types'

const store = useHistoryStore()

const sorting = ref<SortingState>([])
const searchInput = ref(store.search)

const movementTypeLabels: Record<string, string> = {
  receipt: 'Приход',
  shipment: 'Расход',
  transfer: 'Перемещение',
}

type MovementTypeSelectValue = MovementType | 'all'

const movementTypeOptions = [
  { label: 'Все типы', value: 'all' },
  { label: 'Приход', value: 'receipt' },
  { label: 'Расход', value: 'shipment' },
  { label: 'Перемещение', value: 'transfer' },
]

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

const movementTypeSelectValue = computed<MovementTypeSelectValue>({
  get: () => store.movementTypeFilter || 'all',
  set: (value) => store.setMovementTypeFilter(value === 'all' ? '' : value),
})

function onMovementTypeChange(value: string) {
  movementTypeSelectValue.value = value as MovementTypeSelectValue
}

const columns: ColumnDef<Movement, unknown>[] = [
  {
    accessorKey: 'created_at',
    header: 'Дата',
    cell: ({ row }) => new Date(row.original.created_at).toLocaleString('ru-RU'),
  },
  {
    accessorKey: 'movement_type',
    header: 'Тип',
    cell: ({ row }) => movementTypeLabels[row.original.movement_type] ?? row.original.movement_type,
  },
  { accessorKey: 'product_id', header: 'ID товара' },
  { accessorKey: 'product_name', header: 'Товар' },
  {
    accessorKey: 'from_warehouse_id',
    header: 'ID склада отпр.',
    cell: ({ row }) => row.original.from_warehouse_id ?? '—',
  },
  {
    accessorKey: 'from_warehouse_name',
    header: 'Склад отправитель',
    cell: ({ row }) => row.original.from_warehouse_name ?? '—',
  },
  {
    accessorKey: 'to_warehouse_id',
    header: 'ID склада получ.',
    cell: ({ row }) => row.original.to_warehouse_id ?? '—',
  },
  {
    accessorKey: 'to_warehouse_name',
    header: 'Склад получатель',
    cell: ({ row }) => row.original.to_warehouse_name ?? '—',
  },
  { accessorKey: 'quantity', header: 'Количество' },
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
    <h2 class="text-2xl font-bold mb-6">История движений</h2>

    <div class="flex items-center gap-4 mb-4">
      <UInput
        :model-value="searchInput"
        placeholder="Поиск..."
        icon="i-lucide-search"
        class="w-80"
        @update:model-value="onSearchInput"
      />
      <USelect
        :model-value="movementTypeSelectValue"
        :items="movementTypeOptions"
        value-key="value"
        placeholder="Тип операции"
        class="w-52"
        @update:model-value="onMovementTypeChange"
      />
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
