<script setup lang="ts">
import { useMovementsStore } from '../stores/movements'
import { useHistoryStore } from '../stores/history'
import { useProductsStore } from '../stores/products'
import { useWarehousesStore } from '../stores/warehouses'
import { useNotify } from '../composables/useNotify'
import { productsApi, warehousesApi } from '../api/client'
import InfiniteSelect from '../components/InfiniteSelect.vue'

const movementsStore = useMovementsStore()
const historyStore = useHistoryStore()
const productsStore = useProductsStore()
const warehousesStore = useWarehousesStore()
const toast = useToast()
const { withNotification } = useNotify(toast)

const tabs = [
  { label: 'Приход', slot: 'receipt', value: 'receipt', icon: 'i-lucide-package-plus' },
  { label: 'Расход', slot: 'shipment', value: 'shipment', icon: 'i-lucide-package-minus' },
  { label: 'Перемещение', slot: 'transfer', value: 'transfer', icon: 'i-lucide-arrow-right-left' },
]

function fetchProducts(params: { page: number; size: number; search?: string }) {
  return productsApi.getAll(params)
}

function fetchWarehouses(params: { page: number; size: number; search?: string }) {
  return warehousesApi.getAll(params)
}

function onTabChange(value: string | number) {
  if (typeof value === 'string') {
    movementsStore.activeTab = value
  }
}

async function submitReceipt() {
  if (!movementsStore.receiptForm.product_id || !movementsStore.receiptForm.warehouse_id) return
  const result = await withNotification(
    () => movementsStore.createReceipt({
      product_id: movementsStore.receiptForm.product_id!,
      warehouse_id: movementsStore.receiptForm.warehouse_id!,
      quantity: movementsStore.receiptForm.quantity,
      comment: movementsStore.receiptForm.comment || null,
    }),
    { loading: 'Оформление прихода...', success: 'Приход оформлен' },
  )
  if (result) {
    movementsStore.resetReceiptForm()
    historyStore.fetchItems()
    productsStore.fetchItems()
    warehousesStore.fetchItems()
  }
}

async function submitShipment() {
  if (!movementsStore.shipmentForm.product_id || !movementsStore.shipmentForm.warehouse_id) return
  const result = await withNotification(
    () => movementsStore.createShipment({
      product_id: movementsStore.shipmentForm.product_id!,
      warehouse_id: movementsStore.shipmentForm.warehouse_id!,
      quantity: movementsStore.shipmentForm.quantity,
      comment: movementsStore.shipmentForm.comment || null,
    }),
    { loading: 'Оформление расхода...', success: 'Расход оформлен' },
  )
  if (result) {
    movementsStore.resetShipmentForm()
    historyStore.fetchItems()
    productsStore.fetchItems()
    warehousesStore.fetchItems()
  }
}

async function submitTransfer() {
  if (!movementsStore.transferForm.product_id || !movementsStore.transferForm.from_warehouse_id || !movementsStore.transferForm.to_warehouse_id) return
  const result = await withNotification(
    () => movementsStore.createTransfer({
      product_id: movementsStore.transferForm.product_id!,
      from_warehouse_id: movementsStore.transferForm.from_warehouse_id!,
      to_warehouse_id: movementsStore.transferForm.to_warehouse_id!,
      quantity: movementsStore.transferForm.quantity,
      comment: movementsStore.transferForm.comment || null,
    }),
    { loading: 'Оформление перемещения...', success: 'Перемещение оформлено' },
  )
  if (result) {
    movementsStore.resetTransferForm()
    historyStore.fetchItems()
    productsStore.fetchItems()
    warehousesStore.fetchItems()
  }
}
</script>

<template>
  <div>
    <h2 class="text-2xl font-bold mb-6">Операции</h2>

    <UTabs :items="tabs" :unmount-on-hide="false" :default-value="movementsStore.activeTab" @update:model-value="onTabChange">
      <template #receipt>
        <UCard class="mt-4">
          <div class="flex flex-col gap-4 max-w-lg">
            <UFormField label="Товар" required>
              <InfiniteSelect
                v-model="movementsStore.receiptForm.product_id"
                :fetch-fn="fetchProducts"
                placeholder="Выберите товар"
              />
            </UFormField>
            <UFormField label="Склад получения" required>
              <InfiniteSelect
                v-model="movementsStore.receiptForm.warehouse_id"
                :fetch-fn="fetchWarehouses"
                placeholder="Выберите склад"
              />
            </UFormField>
            <UFormField label="Количество" required>
              <UInput v-model.number="movementsStore.receiptForm.quantity" type="number" placeholder="0" />
            </UFormField>
            <UFormField label="Комментарий">
              <UTextarea v-model="movementsStore.receiptForm.comment" placeholder="Комментарий к операции..." :rows="2" />
            </UFormField>
            <div>
              <UButton label="Оформить приход" icon="i-lucide-package-plus" @click="submitReceipt" />
            </div>
          </div>
        </UCard>
      </template>

      <template #shipment>
        <UCard class="mt-4">
          <div class="flex flex-col gap-4 max-w-lg">
            <UFormField label="Товар" required>
              <InfiniteSelect
                v-model="movementsStore.shipmentForm.product_id"
                :fetch-fn="fetchProducts"
                placeholder="Выберите товар"
              />
            </UFormField>
            <UFormField label="Склад списания" required>
              <InfiniteSelect
                v-model="movementsStore.shipmentForm.warehouse_id"
                :fetch-fn="fetchWarehouses"
                placeholder="Выберите склад"
              />
            </UFormField>
            <UFormField label="Количество" required>
              <UInput v-model.number="movementsStore.shipmentForm.quantity" type="number" placeholder="0" />
            </UFormField>
            <UFormField label="Комментарий">
              <UTextarea v-model="movementsStore.shipmentForm.comment" placeholder="Комментарий к операции..." :rows="2" />
            </UFormField>
            <div>
              <UButton label="Оформить расход" icon="i-lucide-package-minus" @click="submitShipment" />
            </div>
          </div>
        </UCard>
      </template>

      <template #transfer>
        <UCard class="mt-4">
          <div class="flex flex-col gap-4 max-w-lg">
            <UFormField label="Товар" required>
              <InfiniteSelect
                v-model="movementsStore.transferForm.product_id"
                :fetch-fn="fetchProducts"
                placeholder="Выберите товар"
              />
            </UFormField>
            <UFormField label="Склад отправитель" required>
              <InfiniteSelect
                v-model="movementsStore.transferForm.from_warehouse_id"
                :fetch-fn="fetchWarehouses"
                placeholder="Выберите склад"
              />
            </UFormField>
            <UFormField label="Склад получатель" required>
              <InfiniteSelect
                v-model="movementsStore.transferForm.to_warehouse_id"
                :fetch-fn="fetchWarehouses"
                placeholder="Выберите склад"
              />
            </UFormField>
            <UFormField label="Количество" required>
              <UInput v-model.number="movementsStore.transferForm.quantity" type="number" placeholder="0" />
            </UFormField>
            <UFormField label="Комментарий">
              <UTextarea v-model="movementsStore.transferForm.comment" placeholder="Комментарий к операции..." :rows="2" />
            </UFormField>
            <div>
              <UButton label="Оформить перемещение" icon="i-lucide-arrow-right-left" @click="submitTransfer" />
            </div>
          </div>
        </UCard>
      </template>
    </UTabs>
  </div>
</template>
