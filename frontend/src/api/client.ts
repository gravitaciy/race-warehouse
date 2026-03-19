import type {
  PaginatedResponse,
  Product,
  ProductCreate,
  ProductDetail,
  Warehouse,
  WarehouseCreate,
  Movement,
  ReceiptCreate,
  ShipmentCreate,
  TransferCreate,
  QueryParams,
} from '../types'

// VITE_API_BASE_URL - адрес бэкенда без суффикса `/api`.
// Пример: http://localhost:8000
const BASE_URL = `${(import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000').replace(/\/$/, '')}/api`

function buildQueryString(params: QueryParams): string {
  const parts: string[] = []
  if (params.page) parts.push(`page=${params.page}`)
  if (params.size) parts.push(`size=${params.size}`)
  if (params.search) parts.push(`search=${encodeURIComponent(params.search)}`)
  if (params.sort) parts.push(`sort=${encodeURIComponent(params.sort)}`)
  if (params.filters && Object.keys(params.filters).length > 0) {
    parts.push(`filters=${encodeURIComponent(JSON.stringify(params.filters))}`)
  }
  return parts.length ? `?${parts.join('&')}` : ''
}

async function request<T>(url: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE_URL}${url}`, {
    headers: {
      'Content-Type': 'application/json',
    },
    ...options,
  })
  if (!res.ok) {
    const body = await res.json().catch(() => ({ detail: `HTTP ${res.status}` }))
    throw new Error(body.detail || `HTTP ${res.status}`)
  }
  return res.json()
}

export const productsApi = {
  getAll: (params: QueryParams = {}) =>
    request<PaginatedResponse<Product>>(`/products${buildQueryString(params)}`),

  getById: (id: number) =>
    request<ProductDetail>(`/products/${id}`),

  create: (data: ProductCreate) =>
    request<Product>('/products', { method: 'POST', body: JSON.stringify(data) }),
}

export const warehousesApi = {
  getAll: (params: QueryParams = {}) =>
    request<PaginatedResponse<Warehouse>>(`/warehouses${buildQueryString(params)}`),

  create: (data: WarehouseCreate) =>
    request<Warehouse>('/warehouses', { method: 'POST', body: JSON.stringify(data) }),
}

export const movementsApi = {
  getAll: (params: QueryParams = {}) =>
    request<PaginatedResponse<Movement>>(`/movements${buildQueryString(params)}`),

  createReceipt: (data: ReceiptCreate) =>
    request<Movement>('/movements/receipt', { method: 'POST', body: JSON.stringify(data) }),

  createShipment: (data: ShipmentCreate) =>
    request<Movement>('/movements/shipment', { method: 'POST', body: JSON.stringify(data) }),

  createTransfer: (data: TransferCreate) =>
    request<Movement>('/movements/transfer', { method: 'POST', body: JSON.stringify(data) }),
}
