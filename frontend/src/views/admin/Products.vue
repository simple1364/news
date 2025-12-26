<template>
  <div class="admin-products">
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
        <div class="toolbar">
          <h2>商品管理</h2>
          <el-button type="primary" @click="showAddDialog = true">添加商品</el-button>
        </div>
        <el-table :data="products" style="width: 100%">
          <el-table-column prop="name" label="商品名称" />
          <el-table-column prop="price" label="价格" />
          <el-table-column prop="stock" label="库存" />
          <el-table-column prop="status" label="状态">
            <template #default="scope">
              <el-tag :type="scope.row.status === 'active' ? 'success' : 'info'">
                {{ scope.row.status === 'active' ? '上架' : '下架' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作">
            <template #default="scope">
              <el-button size="small" @click="editProduct(scope.row)">编辑</el-button>
              <el-button
                size="small"
                :type="scope.row.status === 'active' ? 'warning' : 'success'"
                @click="toggleStatus(scope.row)"
              >
                {{ scope.row.status === 'active' ? '下架' : '上架' }}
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

const products = ref([])
const showAddDialog = ref(false)

const loadProducts = async () => {
  try {
    const response = await api.get('/products/products/')
    products.value = response.data.results || response.data
  } catch (error) {
    ElMessage.error('加载商品失败')
  }
}

const editProduct = (product) => {
  ElMessage.info('编辑功能开发中')
}

const toggleStatus = async (product) => {
  try {
    const newStatus = product.status === 'active' ? 'inactive' : 'active'
    await api.patch(`/products/products/${product.id}/`, { status: newStatus })
    ElMessage.success('操作成功')
    loadProducts()
  } catch (error) {
    ElMessage.error('操作失败')
  }
}

onMounted(() => {
  loadProducts()
})
</script>

<style scoped>
.admin-products {
  min-height: 100vh;
  background: #f5f7fa;
}

.sidebar {
  background: #fff;
  min-height: calc(100vh - 60px);
}

.toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}
</style>






