<template>
  <div class="admin-orders">
    <NavBar />
    <el-container>
      <el-aside width="200px" class="sidebar">
        <el-menu router>
          <el-menu-item index="/admin">仪表盘</el-menu-item>
          <el-menu-item index="/admin/products">商品管理</el-menu-item>
          <el-menu-item index="/admin/orders">订单管理</el-menu-item>
          <el-menu-item index="/admin/analytics">数据分析</el-menu-item>
        </el-menu>
      </el-aside>
      <el-main>
        <h2>订单管理</h2>
        <el-table :data="orders" style="width: 100%">
          <el-table-column prop="order_no" label="订单号" />
          <el-table-column prop="user_username" label="用户" />
          <el-table-column prop="total_amount" label="金额" />
          <el-table-column prop="status" label="状态">
            <template #default="scope">
              <el-tag :type="getStatusType(scope.row.status)">
                {{ getStatusText(scope.row.status) }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作">
            <template #default="scope">
              <el-button
                v-if="scope.row.status === 'paid'"
                size="small"
                type="primary"
                @click="shipOrder(scope.row)"
              >
                发货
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
import { ElMessage } from 'element-plus'

const orders = ref([])

const statusMap = {
  pending: '待付款',
  paid: '已付款',
  shipped: '已发货',
  delivered: '已送达',
  cancelled: '已取消'
}

const getStatusText = (status) => statusMap[status] || status
const getStatusType = (status) => {
  const typeMap = {
    pending: 'warning',
    paid: 'info',
    shipped: 'success'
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

const shipOrder = async (order) => {
  try {
    await api.post(`/orders/orders/${order.id}/ship/`)
    ElMessage.success('发货成功')
    loadOrders()
  } catch (error) {
    ElMessage.error('发货失败')
  }
}

onMounted(() => {
  loadOrders()
})
</script>

<style scoped>
.admin-orders {
  min-height: 100vh;
  background: #f5f7fa;
}

.sidebar {
  background: #fff;
  min-height: calc(100vh - 60px);
}
</style>






