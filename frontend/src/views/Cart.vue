<template>
  <div class="cart-page">
    <NavBar />
    <el-container>
      <el-main>
        <h2>购物车</h2>
        <el-empty v-if="cartItems.length === 0" description="购物车是空的" />
        <div v-else>
          <el-table :data="cartItems">
            <el-table-column label="商品" width="300">
              <template #default="scope">
                <div style="display: flex; align-items: center; gap: 10px">
                  <img :src="scope.row.image" style="width: 60px; height: 60px" />
                  <span>{{ scope.row.name }}</span>
                </div>
              </template>
            </el-table-column>
            <el-table-column label="价格" prop="price" />
            <el-table-column label="数量" prop="quantity" />
            <el-table-column label="小计" prop="subtotal" />
            <el-table-column label="操作">
              <el-button size="small" type="danger">删除</el-button>
            </el-table-column>
          </el-table>
          <div class="cart-footer">
            <div class="total">总计：¥{{ totalAmount }}</div>
            <el-button type="primary" size="large">结算</el-button>
          </div>
        </div>
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import NavBar from '@/components/NavBar.vue'

const cartItems = ref([])
const totalAmount = computed(() => {
  return cartItems.value.reduce((sum, item) => sum + item.subtotal, 0)
})
</script>

<style scoped>
.cart-page {
  min-height: 100vh;
  background: #f5f7fa;
}

.cart-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 20px;
  padding: 20px;
  background: #fff;
}

.total {
  font-size: 20px;
  font-weight: bold;
  color: #f56c6c;
}
</style>






