<script setup lang="ts">
import { ref, watch, nextTick, onBeforeUnmount, computed } from 'vue'
import type { PaginatedResponse } from '../types'

interface SelectOption {
  label: string
  value: number
}

interface Props {
  modelValue: number | null
  placeholder?: string
  fetchFn: (params: { page: number; size: number; search?: string }) => Promise<PaginatedResponse<unknown>>
  labelKey?: string
  valueKey?: string
}

const props = withDefaults(defineProps<Props>(), {
  placeholder: 'Выберите...',
  labelKey: 'name',
  valueKey: 'id',
})

const emit = defineEmits<{
  'update:modelValue': [value: number | null]
}>()

const open = ref(false)
const searchQuery = ref('')
const items = ref<SelectOption[]>([])
const currentPage = ref(1)
const totalPages = ref(1)
const loading = ref(false)
const scrollContainer = ref<HTMLElement | null>(null)
const sentinel = ref<HTMLElement | null>(null)

const selectedLabel = computed(() => {
  const item = items.value.find(i => i.value === props.modelValue)
  return item?.label ?? ''
})

async function loadMore() {
  if (loading.value || currentPage.value > totalPages.value) return
  loading.value = true
  try {
    const params: { page: number; size: number; search?: string } = {
      page: currentPage.value,
      size: 10,
    }
    if (searchQuery.value) params.search = searchQuery.value
    const result = await props.fetchFn(params)
    const newItems: SelectOption[] = result.items.map((item) => {
      const record = item && typeof item === 'object' ? (item as Record<string, unknown>) : {}
      return {
        label: String(record[props.labelKey] ?? ''),
        value: Number(record[props.valueKey]),
      }
    })
    if (currentPage.value === 1) {
      items.value = newItems
    } else {
      items.value = [...items.value, ...newItems]
    }
    totalPages.value = result.pages
    currentPage.value++
  } finally {
    loading.value = false
  }
}

function reset() {
  currentPage.value = 1
  totalPages.value = 1
  items.value = []
}

let searchDebounce: ReturnType<typeof setTimeout> | null = null
watch(searchQuery, () => {
  if (searchDebounce) clearTimeout(searchDebounce)
  searchDebounce = setTimeout(() => {
    reset()
    loadMore()
  }, 300)
})

watch(open, (isOpen) => {
  if (isOpen) {
    reset()
    loadMore()
  }
})

let observer: IntersectionObserver | null = null

function setupObserver() {
  observer?.disconnect()
  if (!sentinel.value || !scrollContainer.value) return
  observer = new IntersectionObserver(
    (entries) => {
      if (entries[0]?.isIntersecting && !loading.value && currentPage.value <= totalPages.value) {
        loadMore()
      }
    },
    { root: scrollContainer.value, threshold: 0.1 },
  )
  observer.observe(sentinel.value)
}

watch([sentinel, scrollContainer, open], () => {
  if (open.value) {
    nextTick(setupObserver)
  }
})

onBeforeUnmount(() => {
  observer?.disconnect()
  if (searchDebounce) clearTimeout(searchDebounce)
})

function selectItem(item: SelectOption) {
  emit('update:modelValue', item.value)
  open.value = false
}
</script>

<template>
  <UPopover v-model:open="open" :content="{ align: 'start' }">
    <UButton
      variant="outline"
      :label="selectedLabel || placeholder"
      trailing-icon="i-lucide-chevron-down"
      block
      class="justify-between"
      :color="selectedLabel ? 'neutral' : 'neutral'"
    />
    <template #content>
      <div class="w-72 p-2">
        <UInput
          v-model="searchQuery"
          placeholder="Поиск..."
          icon="i-lucide-search"
          size="sm"
          class="mb-2"
          autofocus
        />
        <div ref="scrollContainer" class="max-h-56 overflow-y-auto">
          <div
            v-for="item in items"
            :key="item.value"
            class="px-3 py-2 rounded cursor-pointer text-sm transition-colors"
            :class="item.value === modelValue
              ? 'bg-(--ui-primary) text-(--ui-bg) font-medium'
              : 'hover:bg-(--ui-bg-elevated)'"
            @click="selectItem(item)"
          >
            {{ item.label }}
          </div>
          <div v-if="items.length === 0 && !loading" class="px-3 py-4 text-center text-sm text-(--ui-text-muted)">
            Ничего не найдено
          </div>
          <div ref="sentinel" class="h-1" />
          <div v-if="loading" class="flex justify-center py-2">
            <UIcon name="i-lucide-loader-circle" class="animate-spin" />
          </div>
        </div>
      </div>
    </template>
  </UPopover>
</template>
