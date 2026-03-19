<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useProductsStore } from '../stores/products'
import { useNotify } from '../composables/useNotify'

const store = useProductsStore()
const toast = useToast()
const { withNotification } = useNotify(toast)

const open = ref(false)

const form = reactive({
  sku: '',
  name: '',
  description: '',
  price: 0,
})

function resetForm() {
  form.sku = ''
  form.name = ''
  form.description = ''
  form.price = 0
}

async function handleSubmit() {
  const result = await withNotification(
    () => store.create({
      sku: form.sku,
      name: form.name,
      description: form.description || null,
      price: form.price,
    }),
    { loading: 'Создание товара...', success: 'Товар успешно создан' },
  )
  if (result) {
    open.value = false
    resetForm()
  }
}
</script>

<template>
  <UModal v-model:open="open" title="Добавить товар" description="Заполните данные нового товара">
    <UButton label="Добавить товар" icon="i-lucide-plus" />

    <template #body>
      <div class="flex flex-col gap-4">
        <UFormField label="Артикул (SKU)" required>
          <UInput v-model="form.sku" placeholder="KART-BRAKE-PAD-001" />
        </UFormField>
        <UFormField label="Название" required>
          <UInput v-model="form.name" placeholder="Тормозные колодки CRG" />
        </UFormField>
        <UFormField label="Описание">
          <UTextarea v-model="form.description" placeholder="Описание товара..." :rows="3" />
        </UFormField>
        <UFormField label="Цена (руб.)" required>
          <UInput v-model.number="form.price" type="number" placeholder="4500" />
        </UFormField>
      </div>
    </template>

    <template #footer>
      <div class="flex justify-end gap-2">
        <UButton variant="outline" label="Отмена" @click="open = false" />
        <UButton label="Создать" @click="handleSubmit" />
      </div>
    </template>
  </UModal>
</template>
