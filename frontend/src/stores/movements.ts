import { defineStore } from 'pinia'
import { reactive, ref } from 'vue'
import { movementsApi } from '../api/client'
import type { ReceiptCreate, ShipmentCreate, TransferCreate, Movement } from '../types'

export const useMovementsStore = defineStore('movements', () => {
  const activeTab = ref('receipt')

  const receiptForm = reactive({
    product_id: null as number | null,
    warehouse_id: null as number | null,
    quantity: 0,
    comment: '',
  })

  const shipmentForm = reactive({
    product_id: null as number | null,
    warehouse_id: null as number | null,
    quantity: 0,
    comment: '',
  })

  const transferForm = reactive({
    product_id: null as number | null,
    from_warehouse_id: null as number | null,
    to_warehouse_id: null as number | null,
    quantity: 0,
    comment: '',
  })

  function resetReceiptForm() {
    receiptForm.product_id = null
    receiptForm.warehouse_id = null
    receiptForm.quantity = 0
    receiptForm.comment = ''
  }

  function resetShipmentForm() {
    shipmentForm.product_id = null
    shipmentForm.warehouse_id = null
    shipmentForm.quantity = 0
    shipmentForm.comment = ''
  }

  function resetTransferForm() {
    transferForm.product_id = null
    transferForm.from_warehouse_id = null
    transferForm.to_warehouse_id = null
    transferForm.quantity = 0
    transferForm.comment = ''
  }

  async function createReceipt(data: ReceiptCreate): Promise<Movement> {
    return movementsApi.createReceipt(data)
  }

  async function createShipment(data: ShipmentCreate): Promise<Movement> {
    return movementsApi.createShipment(data)
  }

  async function createTransfer(data: TransferCreate): Promise<Movement> {
    return movementsApi.createTransfer(data)
  }

  return {
    activeTab,
    receiptForm, shipmentForm, transferForm,
    resetReceiptForm, resetShipmentForm, resetTransferForm,
    createReceipt, createShipment, createTransfer,
  }
})
