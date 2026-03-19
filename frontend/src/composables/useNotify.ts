interface ToastInstance {
  id: string | number
}

interface ToastApi {
  add: (opts: Record<string, unknown>) => ToastInstance
  remove: (id: string | number) => void
}

export function useNotify(toast: ToastApi) {
  async function withNotification<T>(
    action: () => Promise<T>,
    messages: { loading: string; success: string },
  ): Promise<T | null> {
    const loadingToast = toast.add({
      title: messages.loading,
      icon: 'i-lucide-loader-circle',
      duration: 0,
    })
    try {
      const result = await action()
      toast.remove(loadingToast.id)
      toast.add({
        title: messages.success,
        color: 'success',
        icon: 'i-lucide-circle-check',
        duration: 3000,
      })
      return result
    } catch (error: unknown) {
      toast.remove(loadingToast.id)
      const message = error instanceof Error ? error.message : 'Неизвестная ошибка'
      toast.add({
        title: 'Ошибка',
        description: message,
        color: 'error',
        icon: 'i-lucide-circle-x',
        duration: 3000,
      })
      return null
    }
  }

  return { withNotification }
}
