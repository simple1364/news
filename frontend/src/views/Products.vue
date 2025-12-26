<template>
  <div class="products-page">
    <NavBar />
    <el-container>
      <el-aside width="200px" class="sidebar">
        <h3>商品分类</h3>
        <el-menu>
          <el-menu-item index="all" @click="selectedCategory = null">全部</el-menu-item>
          <el-menu-item
            v-for="category in categories"
            :key="category.id"
            :index="String(category.id)"
            @click="selectedCategory = category.id"
          >
            {{ category.name }}
          </el-menu-item>
        </el-menu>
        <h3 style="margin-top: 20px">热门IP</h3>
        <el-tag
          v-for="ip in animeIPs"
          :key="ip"
          class="ip-tag"
          @click="selectedIP = ip"
        >
          {{ ip }}
        </el-tag>
      </el-aside>
      <el-main>
        <div class="toolbar">
          <el-input
            v-model="searchKeyword"
            placeholder="搜索商品"
            style="width: 300px"
            @keyup.enter="loadProducts"
          >
            <template #append>
              <el-button @click="loadProducts">搜索</el-button>
            </template>
          </el-input>
          <el-select v-model="sortBy" @change="loadProducts" style="width: 150px">
            <el-option label="最新" value="-created_at" />
            <el-option label="价格低到高" value="price" />
            <el-option label="价格高到低" value="-price" />
            <el-option label="最热" value="-view_count" />
          </el-select>
        </div>
        <el-row :gutter="20">
          <el-col :span="6" v-for="product in products" :key="product.id">
            <el-card :body-style="{ padding: '0px' }" @click="goToProduct(product.id)">
              <img :src="product.image || '/placeholder.png'" class="product-image" />
              <div style="padding: 14px">
                <div class="product-name">{{ product.name }}</div>
                <div class="product-ip" v-if="product.anime_ip">{{ product.anime_ip }}</div>
                <div class="product-price">¥{{ product.price }}</div>
              </div>
            </el-card>
          </el-col>
        </el-row>
        <el-pagination
          v-model:current-page="currentPage"
          :page-size="pageSize"
          :total="total"
          layout="prev, pager, next"
          @current-change="loadProducts"
          style="margin-top: 20px; justify-content: center"
        />
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import NavBar from '@/components/NavBar.vue'
import api from '@/api'

const router = useRouter()
const categories = ref([])
const products = ref([])
const animeIPs = ref([])
const selectedCategory = ref(null)
const selectedIP = ref(null)
const searchKeyword = ref('')
const sortBy = ref('-created_at')
const currentPage = ref(1)
const pageSize = ref(20)
const total = ref(0)

const goToProduct = (id) => {
  router.push(`/products/${id}`)
}

const loadCategories = async () => {
  try {
    const response = await api.get('/products/categories/')
    categories.value = response.data
  } catch (error) {
    console.error('加载分类失败:', error)
  }
}

const loadProducts = async () => {
  try {
    const params = {
      page: currentPage.value,
      status: 'active',
      ordering: sortBy.value
    }
    if (selectedCategory.value) {
      params.category = selectedCategory.value
    }
    if (selectedIP.value) {
      params.anime_ip = selectedIP.value
    }
    if (searchKeyword.value) {
      params.search = searchKeyword.value
    }
    const response = await api.get('/products/products/', { params })
    products.value = response.data.results || response.data
    total.value = response.data.count || products.value.length
  } catch (error) {
    console.error('加载商品失败:', error)
  }
}

watch([selectedCategory, selectedIP], () => {
  currentPage.value = 1
  loadProducts()
})

onMounted(() => {
  loadCategories()
  loadProducts()
})
</script>

<style scoped>
.products-page {
  min-height: 100vh;
  background: #f5f7fa;
}

.sidebar {
  background: #fff;
  padding: 20px;
  min-height: calc(100vh - 60px);
}

.product-image {
  width: 100%;
  height: 200px;
  object-fit: cover;
  display: block;
}

.product-name {
  font-size: 14px;
  margin-bottom: 4px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.product-ip {
  font-size: 12px;
  color: #909399;
  margin-bottom: 8px;
}

.product-price {
  color: #f56c6c;
  font-size: 18px;
  font-weight: bold;
}

.toolbar {
  display: flex;
  justify-content: space-between;
  margin-bottom: 20px;
}

.ip-tag {
  margin-right: 8px;
  margin-bottom: 8px;
  cursor: pointer;
}
</style>






