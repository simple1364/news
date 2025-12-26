<template>
  <div class="product-detail">
    <NavBar />
    <el-container>
      <el-main>
        <div class="detail-container" v-if="product">
          <div class="product-images">
            <el-image :src="product.image || '/placeholder.png'" fit="cover" />
          </div>
          <div class="product-info">
            <h1>{{ product.name }}</h1>
            <div class="meta">
              <el-tag type="info">{{ product.category_name }}</el-tag>
              <el-tag v-if="product.anime_ip">{{ product.anime_ip }}</el-tag>
            </div>
            <div class="price">¥{{ product.price }}</div>
            <div class="stock">
              库存：<span :class="{ 'low-stock': product.is_low_stock }">{{ product.stock }}</span>
            </div>
            <div class="description">
              <h3>商品描述</h3>
              <p>{{ product.description }}</p>
            </div>
            <div class="actions">
              <el-input-number v-model="quantity" :min="1" :max="product.stock" />
              <el-button type="primary" @click="addToCart" :disabled="product.stock === 0">
                加入购物车
              </el-button>
              <el-button
                :type="product.is_favorited ? 'success' : 'default'"
                @click="toggleFavorite"
              >
                {{ product.is_favorited ? '已收藏' : '收藏' }}
              </el-button>
            </div>
          </div>
        </div>
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import NavBar from '@/components/NavBar.vue'
import api from '@/api'
import { ElMessage } from 'element-plus'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const product = ref(null)
const quantity = ref(1)

const loadProduct = async () => {
  try {
    const response = await api.get(`/products/products/${route.params.id}/`)
    product.value = response.data
  } catch (error) {
    ElMessage.error('加载商品失败')
    router.push('/products')
  }
}

const toggleFavorite = async () => {
  if (!userStore.isAuthenticated) {
    ElMessage.warning('请先登录')
    router.push('/login')
    return
  }
  try {
    if (product.value.is_favorited) {
      await api.delete(`/products/products/${product.value.id}/favorite/`)
      product.value.is_favorited = false
      ElMessage.success('取消收藏')
    } else {
      await api.post(`/products/products/${product.value.id}/favorite/`)
      product.value.is_favorited = true
      ElMessage.success('收藏成功')
    }
  } catch (error) {
    ElMessage.error('操作失败')
  }
}

const addToCart = () => {
  // TODO: 实现购物车功能
  ElMessage.info('购物车功能开发中')
}

onMounted(() => {
  loadProduct()
})
</script>

<style scoped>
.product-detail {
  min-height: 100vh;
  background: #f5f7fa;
}

.detail-container {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  gap: 40px;
  padding: 20px;
  background: #fff;
  border-radius: 8px;
}

.product-images {
  flex: 1;
}

.product-info {
  flex: 1;
}

.product-info h1 {
  font-size: 24px;
  margin-bottom: 16px;
}

.meta {
  margin-bottom: 20px;
}

.meta .el-tag {
  margin-right: 8px;
}

.price {
  font-size: 32px;
  color: #f56c6c;
  font-weight: bold;
  margin-bottom: 16px;
}

.stock {
  margin-bottom: 20px;
}

.low-stock {
  color: #f56c6c;
}

.description {
  margin-bottom: 30px;
}

.actions {
  display: flex;
  gap: 10px;
  align-items: center;
}
</style>






