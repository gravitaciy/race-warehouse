<script setup lang="ts">
import { useProductsStore } from '../stores/products'
import type { StockWithWarehouse } from '../types'

const open = defineModel<boolean>({ required: true })
const store = useProductsStore()

const stockColumns = [
  {
    id: 'warehouseName',
    accessorFn: (row: StockWithWarehouse) => row.warehouse.name,
    header: 'Склад',
  },
  {
    id: 'warehouseLocation',
    accessorFn: (row: StockWithWarehouse) => row.warehouse.location ?? '—',
    header: 'Адрес',
  },
  {
    accessorKey: 'quantity' as const,
    header: 'Количество',
  },
]
</script>

<template>
  <UModal v-model:open="open" title="Информация о товаре" :ui="{ content: 'sm:max-w-2xl' }">
    <template #body>
      <div v-if="store.detailLoading" class="flex justify-center py-8">
        <UIcon name="i-lucide-loader-circle" class="animate-spin text-2xl" />
      </div>
      <div v-else-if="store.selectedProduct" class="space-y-6">
        <div class="grid grid-cols-2 gap-4">
          <div>
            <div class="text-sm text-(--ui-text-muted)">Артикул</div>
            <div class="font-medium">{{ store.selectedProduct.sku }}</div>
          </div>
          <div>
            <div class="text-sm text-(--ui-text-muted)">Название</div>
            <div class="font-medium">{{ store.selectedProduct.name }}</div>
          </div>
          <div>
            <div class="text-sm text-(--ui-text-muted)">Цена</div>
            <div class="font-medium">{{ store.selectedProduct.price }} руб.</div>
          </div>
          <div>
            <div class="text-sm text-(--ui-text-muted)">Общий остаток</div>
            <div class="font-medium">{{ store.selectedProduct.total_stock }}</div>
          </div>
        </div>
        <div v-if="store.selectedProduct.description">
          <div class="text-sm text-(--ui-text-muted) mb-1">Описание</div>
          <p class="text-sm">{{ store.selectedProduct.description }}</p>
        </div>
        <div>
          <h3 class="text-base font-semibold mb-3">Остатки по складам</h3>
          <UTable
            v-if="store.selectedProduct.stocks.length > 0"
            :data="store.selectedProduct.stocks"
            :columns="stockColumns"
          />
          <p v-else class="text-sm text-(--ui-text-muted)">
            Нет остатков на складах
          </p>
        </div>
      </div>
    </template>

    <template #footer>
      <div class="flex justify-end">
        <UButton variant="outline" label="Закрыть" @click="open = false" />
      </div>
    </template>
  </UModal>
</template>
