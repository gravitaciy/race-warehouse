import { defineStore } from 'pinia'
import { ref } from 'vue'
import { warehousesApi } from '../api/client'
import type { Warehouse, WarehouseCreate, QueryParams } from '../types'

export const useWarehousesStore = defineStore('warehouses', () => {
  const items = ref<Warehouse[]>([])
  const total = ref(0)
  const page = ref(1)
  const size = ref(10)
  const pages = ref(0)
  const search = ref('')
  const sort = ref('')
  const loading = ref(false)

  async function fetchItems() {
    loading.value = true
    try {
      const params: QueryParams = { page: page.value, size: size.value }
      if (search.value) params.search = search.value
      if (sort.value) params.sort = sort.value
      const res = await warehousesApi.getAll(params)
      items.value = res.items
      total.value = res.total
      pages.value = res.pages
    } finally {
      loading.value = false
    }
  }

  async function create(data: WarehouseCreate): Promise<Warehouse> {
    const warehouse = await warehousesApi.create(data)
    await fetchItems()
    return warehouse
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

  return {
    items, total, page, size, pages, search, sort, loading,
    fetchItems, create, setPage, setSize, setSearch, setSort,
  }
})
