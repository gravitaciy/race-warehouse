<script setup lang="ts">
import { onMounted, ref, watch, computed, h } from 'vue'
import type { ColumnDef, SortingState } from '@tanstack/vue-table'
import { useProductsStore } from '../stores/products'
import ProductCreateModal from '../components/ProductCreateModal.vue'
import ProductDetailModal from '../components/ProductDetailModal.vue'
import type { Product } from '../types'

const store = useProductsStore()

const sorting = ref<SortingState>([])
const searchInput = ref(store.search)
const detailOpen = ref(false)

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

const columns: ColumnDef<Product, unknown>[] = [
  { accessorKey: 'sku', header: 'Артикул' },
  { accessorKey: 'name', header: 'Название' },
  {
    accessorKey: 'price',
    header: 'Цена (руб.)',
    cell: ({ row }) => `${row.original.price} ₽`,
  },
  { accessorKey: 'total_stock', header: 'Общий остаток' },
  {
    id: 'actions',
    header: '',
    enableSorting: false,
    cell: ({ row }) => h('button', {
      class: 'text-(--ui-primary) hover:underline text-sm cursor-pointer',
      onClick: () => viewProduct(row.original),
    }, 'Подробнее'),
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

async function viewProduct(product: Product) {
  detailOpen.value = true
  await store.fetchDetail(product.id)
}

onMounted(() => {
  store.fetchItems()
})
</script>

<template>
  <div>
    <h2 class="text-2xl font-bold mb-6">Товары</h2>

    <div class="flex items-center justify-between mb-4">
      <UInput
        :model-value="searchInput"
        placeholder="Поиск..."
        icon="i-lucide-search"
        class="w-80"
        @update:model-value="onSearchInput"
      />
      <ProductCreateModal />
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

    <ProductDetailModal v-model="detailOpen" />
  </div>
</template>
