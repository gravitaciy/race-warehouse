import { defineStore } from 'pinia'
import { ref } from 'vue'
import { movementsApi } from '../api/client'
import type { Movement, MovementType, QueryParams } from '../types'

export const useHistoryStore = defineStore('history', () => {
  const items = ref<Movement[]>([])
  const total = ref(0)
  const page = ref(1)
  const size = ref(10)
  const pages = ref(0)
  const search = ref('')
  const sort = ref('')
  const loading = ref(false)
  const movementTypeFilter = ref<MovementType | ''>('')

  async function fetchItems() {
    loading.value = true
    try {
      const params: QueryParams = { page: page.value, size: size.value }
      if (search.value) params.search = search.value
      if (sort.value) params.sort = sort.value
      if (movementTypeFilter.value) {
        params.filters = { movement_type: { $eq: movementTypeFilter.value } }
      }
      const res = await movementsApi.getAll(params)
      items.value = res.items
      total.value = res.total
      pages.value = res.pages
    } finally {
      loading.value = false
    }
  }

  function setPage(p: number) {
    page.value = p
    fetchItems()
  }

  function setSize(s: number) {
    size.value = s
    page.value = 1
    fetchItems()
  }

  function setSearch(q: string) {
    search.value = q
    page.value = 1
    fetchItems()
  }

  function setSort(s: string) {
    sort.value = s
    fetchItems()
  }

  function setMovementTypeFilter(type: MovementType | '') {
    movementTypeFilter.value = type
    page.value = 1
    fetchItems()
  }

  return {
    items, total, page, size, pages, search, sort, loading, movementTypeFilter,
    fetchItems, setPage, setSize, setSearch, setSort, setMovementTypeFilter,
  }
})
