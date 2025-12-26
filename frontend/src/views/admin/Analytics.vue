<template>
  <div class="admin-analytics">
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
        <h2>数据分析</h2>
        <el-card>
          <h3>销售趋势</h3>
          <div ref="salesChart" style="width: 100%; height: 400px"></div>
        </el-card>
        <el-card style="margin-top: 20px">
          <h3>热门IP</h3>
          <el-table :data="hotIPs" style="width: 100%">
            <el-table-column prop="anime_ip" label="IP名称" />
            <el-table-column prop="product_count" label="商品数" />
            <el-table-column prop="total_views" label="浏览量" />
          </el-table>
        </el-card>
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import NavBar from '@/components/NavBar.vue'
import api from '@/api'
import * as echarts from 'echarts'

const salesChart = ref(null)
const hotIPs = ref([])

const loadAnalytics = async () => {
  try {
    const salesResponse = await api.get('/analytics/sales/')
    const preferencesResponse = await api.get('/analytics/preferences/')
    
    // 绘制销售趋势图
    if (salesChart.value) {
      const chart = echarts.init(salesChart.value)
      const option = {
        xAxis: {
          type: 'category',
          data: salesResponse.data.sales_trend.map(item => item.date)
        },
        yAxis: {
          type: 'value'
        },
        series: [
          {
            data: salesResponse.data.sales_trend.map(item => item.sales),
            type: 'line'
          }
        ]
      }
      chart.setOption(option)
    }
    
    hotIPs.value = preferencesResponse.data.hot_ips || []
  } catch (error) {
    console.error('加载数据失败:', error)
  }
}

onMounted(() => {
  loadAnalytics()
})
</script>

<style scoped>
.admin-analytics {
  min-height: 100vh;
  background: #f5f7fa;
}

.sidebar {
  background: #fff;
  min-height: calc(100vh - 60px);
}
</style>






