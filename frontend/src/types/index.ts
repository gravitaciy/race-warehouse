export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  size: number
  pages: number
}

export interface Product {
  id: number
  sku: string
  name: string
  description: string | null
  price: number
  total_stock: number
}

export interface ProductCreate {
  sku: string
  name: string
  description?: string | null
  price: number
}

export interface WarehouseInStock {
  id: number
  name: string
  location: string | null
}

export interface StockWithWarehouse {
  id: number
  warehouse_id: number
  quantity: number
  warehouse: WarehouseInStock
}

export interface ProductDetail extends Product {
  stocks: StockWithWarehouse[]
}

export interface Warehouse {
  id: number
  name: string
  location: string | null
}

export interface WarehouseCreate {
  name: string
  location?: string | null
}

export interface Stock {
  id: number
  product_id: number
  warehouse_id: number
  quantity: number
}

export interface Movement {
  id: number
  product_id: number
  product_name: string | null
  from_warehouse_id: number | null
  from_warehouse_name: string | null
  to_warehouse_id: number | null
  to_warehouse_name: string | null
  quantity: number
  movement_type: MovementType
  comment: string | null
  created_at: string
}

export type MovementType = 'receipt' | 'shipment' | 'transfer'

export interface ReceiptCreate {
  product_id: number
  warehouse_id: number
  quantity: number
  comment?: string | null
}

export interface ShipmentCreate {
  product_id: number
  warehouse_id: number
  quantity: number
  comment?: string | null
}

export interface TransferCreate {
  product_id: number
  from_warehouse_id: number
  to_warehouse_id: number
  quantity: number
  comment?: string | null
}

export interface QueryParams {
  page?: number
  size?: number
  search?: string
  sort?: string
  filters?: Record<string, unknown>
}
