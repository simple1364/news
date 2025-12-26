<template>
  <div class="admin-dashboard">
    <NavBar />
    <el-container>
      <el-aside width="200px" class="sidebar">
        <el-menu router>
          <el-menu-item index="/admin">
            <el-icon><DataBoard /></el-icon>
            <span>仪表盘</span>
          </el-menu-item>
          <el-menu-item index="/admin/products">
            <el-icon><Goods /></el-icon>
            <span>商品管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/orders">
            <el-icon><List /></el-icon>
            <span>订单管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/analytics">
            <el-icon><DataAnalysis /></el-icon>
            <span>数据分析</span>
          </el-menu-item>
        </el-menu>
      </el-aside>
      <el-main>
        <h2>仪表盘</h2>
        <el-row :gutter="20">
          <el-col :span="6">
            <el-card>
              <div class="stat-item">
                <div class="stat-value">{{ stats.today.orders }}</div>
                <div class="stat-label">今日订单</div>
              </div>
            </el-card>
          </el-col>
          <el-col :span="6">
            <el-card>
              <div class="stat-item">
                <div class="stat-value">¥{{ stats.today.sales }}</div>
                <div class="stat-label">今日销售额</div>
              </div>
            </el-card>
          </el-col>
          <el-col :span="6">
            <el-card>
              <div class="stat-item">
                <div class="stat-value">{{ stats.products.total }}</div>
                <div class="stat-label">商品总数</div>
              </div>
            </el-card>
          </el-col>
          <el-col :span="6">
            <el-card>
              <div class="stat-item">
                <div class="stat-value">{{ stats.users.total }}</div>
                <div class="stat-label">用户总数</div>
              </div>
            </el-card>
          </el-col>
        </el-row>
        <el-alert
          v-if="stats.products.low_stock > 0"
          :title="`有 ${stats.products.low_stock} 个商品库存不足`"
          type="warning"
          style="margin-top: 20px"
        />
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import NavBar from '@/components/NavBar.vue'
import api from '@/api'
import { DataBoard, Goods, List, DataAnalysis } from '@element-plus/icons-vue'

const stats = ref({
  today: { orders: 0, sales: 0 },
  products: { total: 0, active: 0, low_stock: 0 },
  users: { total: 0 }
})

const loadStats = async () => {
  try {
    const response = await api.get('/analytics/dashboard/')
    stats.value = response.data
  } catch (error) {
    console.error('加载统计数据失败:', error)
  }
}

onMounted(() => {
  loadStats()
})
</script>

<style scoped>
.admin-dashboard {
  min-height: 100vh;
  background: #f5f7fa;
}

.sidebar {
  background: #fff;
  min-height: calc(100vh - 60px);
}

.stat-item {
  text-align: center;
}

.stat-value {
  font-size: 32px;
  font-weight: bold;
  color: #409eff;
  margin-bottom: 10px;
}

.stat-label {
  color: #909399;
}
</style>






