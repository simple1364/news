<template>
  <div class="orders-page">
    <NavBar />
    <el-container>
      <el-main>
        <h2>我的订单</h2>
        <el-table :data="orders" style="width: 100%">
          <el-table-column prop="order_no" label="订单号" width="180" />
          <el-table-column prop="total_amount" label="订单金额" width="120">
            <template #default="scope">
              ¥{{ scope.row.total_amount }}
            </template>
          </el-table-column>
          <el-table-column prop="status" label="状态" width="120">
            <template #default="scope">
              <el-tag :type="getStatusType(scope.row.status)">
                {{ getStatusText(scope.row.status) }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="创建时间" width="180" />
          <el-table-column label="操作">
            <template #default="scope">
              <el-button size="small" @click="viewDetail(scope.row)">查看详情</el-button>
              <el-button
                v-if="scope.row.status === 'pending'"
                size="small"
                type="primary"
                @click="payOrder(scope.row)"
              >
                支付
              </el-button>
              <el-button
                v-if="['pending', 'paid'].includes(scope.row.status)"
                size="small"
                @click="cancelOrder(scope.row)"
              >
                取消
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import NavBar from '@/components/NavBar.vue'
import api from '@/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const orders = ref([])

const statusMap = {
  pending: '待付款',
  paid: '已付款',
  processing: '处理中',
  shipped: '已发货',
  delivered: '已送达',
  cancelled: '已取消',
  refunded: '已退款'
}

const getStatusText = (status) => statusMap[status] || status
const getStatusType = (status) => {
  const typeMap = {
    pending: 'warning',
    paid: 'info',
    shipped: 'success',
    delivered: 'success',
    cancelled: 'info',
    refunded: 'info'
  }
  return typeMap[status] || ''
}

const loadOrders = async () => {
  try {
    const response = await api.get('/orders/orders/')
    orders.value = response.data.results || response.data
  } catch (error) {
    ElMessage.error('加载订单失败')
  }
}

const viewDetail = (order) => {
  ElMessageBox.alert(
    `订单号: ${order.order_no}\n金额: ¥${order.total_amount}\n状态: ${getStatusText(order.status)}`,
    '订单详情'
  )
}

const payOrder = async (order) => {
  try {
    await api.post(`/orders/orders/${order.id}/pay/`)
    ElMessage.success('支付成功')
    loadOrders()
  } catch (error) {
    ElMessage.error('支付失败')
  }
}

const cancelOrder = async (order) => {
  try {
    await ElMessageBox.confirm('确定要取消订单吗？', '提示', {
      type: 'warning'
    })
    await api.post(`/orders/orders/${order.id}/cancel/`)
    ElMessage.success('订单已取消')
    loadOrders()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('取消订单失败')
    }
  }
}

onMounted(() => {
  loadOrders()
})
</script>

<style scoped>
.orders-page {
  min-height: 100vh;
  background: #f5f7fa;
}

.el-main {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
  background: #fff;
  border-radius: 8px;
  margin-top: 20px;
}
</style>






