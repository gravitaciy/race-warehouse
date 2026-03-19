import { defineStore } from 'pinia'
import { ref } from 'vue'
import { productsApi } from '../api/client'
import type { Product, ProductCreate, ProductDetail, QueryParams } from '../types'

export const useProductsStore = defineStore('products', () => {
  const items = ref<Product[]>([])
  const total = ref(0)
  const page = ref(1)
  const size = ref(10)
  const pages = ref(0)
  const search = ref('')
  const sort = ref('')
  const loading = ref(false)

  const selectedProduct = ref<ProductDetail | null>(null)
  const detailLoading = ref(false)

  async function fetchItems() {
    loading.value = true
    try {
      const params: QueryParams = { page: page.value, size: size.value }
      if (search.value) params.search = search.value
      if (sort.value) params.sort = sort.value
      const res = await productsApi.getAll(params)
      items.value = res.items
      total.value = res.total
      pages.value = res.pages
    } finally {
      loading.value = false
    }
  }

  async function fetchDetail(id: number) {
    detailLoading.value = true
    try {
      selectedProduct.value = await productsApi.getById(id)
    } finally {
      detailLoading.value = false
    }
  }

  async function create(data: ProductCreate): Promise<Product> {
    const product = await productsApi.create(data)
    await fetchItems()
    return product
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
    selectedProduct, detailLoading,
    fetchItems, fetchDetail, create, setPage, setSize, setSearch, setSort,
  }
})
