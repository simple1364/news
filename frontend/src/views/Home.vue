<template>
  <div class="home">
    <NavBar />
    <el-container>
      <el-main>
        <!-- 轮播图 -->
        <el-carousel height="500px" indicator-position="outside" style="margin-top: 20px;">
          <el-carousel-item v-for="item in banners" :key="item">
            <div class="banner-container">
              <img :src="item" alt="banner" class="banner-image" />
            </div>
          </el-carousel-item>
        </el-carousel>

        <!-- 热门商品 -->
        <div class="section">
          <h2>热门商品</h2>
          <div v-if="loading" style="text-align: center; padding: 40px;">
            <el-loading :loading="loading" text="加载中..."></el-loading>
          </div>
          <div v-else-if="error" style="text-align: center; padding: 40px;">
            <el-alert
              :title="error"
              type="error"
              :closable="false"
            />
            <p style="margin-top: 10px; color: #909399;">
              请确保后端服务器已启动（http://localhost:8000）
            </p>
          </div>
          <el-row :gutter="20" v-else-if="hotProducts.length > 0">
            <el-col :span="6" v-for="product in hotProducts" :key="product.id">
              <el-card :body-style="{ padding: '0px' }" @click="goToProduct(product.id)" style="cursor: pointer;">
                <img :src="product.image || '/placeholder.png'" class="product-image" />
                <div style="padding: 14px">
                  <div class="product-name">{{ product.name }}</div>
                  <div class="product-price">¥{{ product.price }}</div>
                </div>
              </el-card>
            </el-col>
          </el-row>
          <div v-else style="text-align: center; padding: 40px; color: #909399;">
            暂无商品数据
          </div>
        </div>

        <!-- 热门IP -->
        <div class="section" v-if="hotIPs.length > 0">
          <h2>热门IP</h2>
          <el-tag v-for="ip in hotIPs" :key="ip.anime_ip" size="large" class="ip-tag">
            {{ ip.anime_ip }}
          </el-tag>
        </div>
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import NavBar from '@/components/NavBar.vue'
import api from '@/api'

const router = useRouter()
const banners = ref([
  '/images/bang-dream-mygo-banner.jpg', // BanG Dream! MyGO!!!!! 毛绒玩具宣传图
  '/images/eva-bilibili-banner.jpg', // 新世纪福音战士 EVA x Bilibili 手办宣传图
  '/images/Ayanami Rei.jpg', // 绫波丽手办
  '/images/Karyl（Princess Mode）.jpg', // Karyl（Princess Mode）魔法少女手办
  '/images/Steins;Gate Makise Kurisu  Reading Steiner.jpg', // Steins;Gate: Makise Kurisu - Reading Steiner 手办
  '/images/fazz-gundam-box.jpg' // FAZZ Ver.Ka 高达模型盒图
])
const hotProducts = ref([])
const hotIPs = ref([])
const loading = ref(false)
const error = ref('')

const goToProduct = (id) => {
  router.push(`/products/${id}`)
}

onMounted(async () => {
  loading.value = true
  error.value = ''
  
  try {
    const response = await api.get('/products/products/?status=active&ordering=-view_count')
    hotProducts.value = response.data.results?.slice(0, 8) || []
  } catch (err) {
    console.error('加载商品失败:', err)
    if (err.code === 'ECONNABORTED') {
      error.value = '请求超时，请检查后端服务器是否运行'
    } else if (err.response) {
      error.value = `API 错误: ${err.response.status} ${err.response.statusText}`
    } else if (err.request) {
      error.value = '无法连接到后端服务器，请确保后端已启动（http://localhost:8000）'
    } else {
      error.value = `加载失败: ${err.message}`
    }
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.home {
  min-height: 100vh;
  background: #f5f7fa;
}

.section {
  margin-top: 40px;
  max-width: 1200px;
  margin-left: auto;
  margin-right: auto;
  padding: 0 20px;
}

.section h2 {
  margin-bottom: 20px;
  color: #303133;
}

.product-image {
  width: 100%;
  height: 200px;
  object-fit: cover;
  display: block;
}

.product-name {
  font-size: 14px;
  margin-bottom: 8px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.product-price {
  color: #f56c6c;
  font-size: 18px;
  font-weight: bold;
}

.ip-tag {
  margin-right: 10px;
  margin-bottom: 10px;
  cursor: pointer;
}

.banner-container {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f5f7fa;
  overflow: hidden;
}

.banner-image {
  width: 100%;
  height: 100%;
  object-fit: contain;
  object-position: center;
}
</style>
