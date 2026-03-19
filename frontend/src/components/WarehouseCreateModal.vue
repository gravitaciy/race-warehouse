<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useWarehousesStore } from '../stores/warehouses'
import { useNotify } from '../composables/useNotify'

const store = useWarehousesStore()
const toast = useToast()
const { withNotification } = useNotify(toast)

const open = ref(false)

const form = reactive({
  name: '',
  location: '',
})

function resetForm() {
  form.name = ''
  form.location = ''
}

async function handleSubmit() {
  const result = await withNotification(
    () => store.create({
      name: form.name,
      location: form.location || null,
    }),
    { loading: 'Создание склада...', success: 'Склад успешно создан' },
  )
  if (result) {
    open.value = false
    resetForm()
  }
}
</script>

<template>
  <UModal v-model:open="open" title="Добавить склад" description="Заполните данные нового склада">
    <UButton label="Добавить склад" icon="i-lucide-plus" />

    <template #body>
      <div class="flex flex-col gap-4">
        <UFormField label="Название" required>
          <UInput v-model="form.name" placeholder="Основной склад" />
        </UFormField>
        <UFormField label="Адрес / Локация">
          <UInput v-model="form.location" placeholder="г. Москва, ул. Трековая, д. 1" />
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
