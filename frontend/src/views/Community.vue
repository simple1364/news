<template>
  <div class="community-page">
    <NavBar />
    <el-container>
      <el-main>
        <div class="header">
          <h2>动漫周边社区</h2>
          <el-button v-if="userStore.isAuthenticated" type="primary" @click="showPostDialog = true">
            发帖
          </el-button>
        </div>
        <el-card v-for="post in posts" :key="post.id" class="post-card">
          <div class="post-header">
            <span class="author">{{ post.author_username }}</span>
            <span class="time">{{ formatTime(post.created_at) }}</span>
          </div>
          <h3>{{ post.title }}</h3>
          <p>{{ post.content }}</p>
          <div class="post-actions">
            <el-button
              :type="post.is_liked ? 'danger' : 'default'"
              @click="toggleLike(post)"
              :disabled="!userStore.isAuthenticated"
            >
              <el-icon><Like /></el-icon>
              {{ post.like_count }}
            </el-button>
            <el-button @click="viewPost(post)">
              <el-icon><ChatLineRound /></el-icon>
              {{ post.comment_count }}
            </el-button>
          </div>
        </el-card>

        <el-dialog v-model="showPostDialog" title="发布帖子" width="600px">
          <el-form :model="postForm" label-width="80px">
            <el-form-item label="标题">
              <el-input v-model="postForm.title" />
            </el-form-item>
            <el-form-item label="内容">
              <el-input v-model="postForm.content" type="textarea" :rows="5" />
            </el-form-item>
          </el-form>
          <template #footer>
            <el-button @click="showPostDialog = false">取消</el-button>
            <el-button type="primary" @click="submitPost">发布</el-button>
          </template>
        </el-dialog>
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import NavBar from '@/components/NavBar.vue'
import api from '@/api'
import { ElMessage } from 'element-plus'
import { Like, ChatLineRound } from '@element-plus/icons-vue'

const router = useRouter()
const userStore = useUserStore()
const posts = ref([])
const showPostDialog = ref(false)
const postForm = ref({
  title: '',
  content: ''
})

const formatTime = (time) => {
  return new Date(time).toLocaleString('zh-CN')
}

const loadPosts = async () => {
  try {
    const response = await api.get('/community/posts/')
    posts.value = response.data.results || response.data
  } catch (error) {
    ElMessage.error('加载帖子失败')
  }
}

const toggleLike = async (post) => {
  if (!userStore.isAuthenticated) {
    ElMessage.warning('请先登录')
    router.push('/login')
    return
  }
  try {
    if (post.is_liked) {
      await api.delete(`/community/posts/${post.id}/like/`)
      post.is_liked = false
      post.like_count--
    } else {
      await api.post(`/community/posts/${post.id}/like/`)
      post.is_liked = true
      post.like_count++
    }
  } catch (error) {
    ElMessage.error('操作失败')
  }
}

const viewPost = (post) => {
  // TODO: 查看帖子详情和评论
  ElMessage.info('帖子详情功能开发中')
}

const submitPost = async () => {
  try {
    await api.post('/community/posts/', postForm.value)
    ElMessage.success('发布成功')
    showPostDialog.value = false
    postForm.value = { title: '', content: '' }
    loadPosts()
  } catch (error) {
    ElMessage.error('发布失败')
  }
}

onMounted(() => {
  loadPosts()
})
</script>

<style scoped>
.community-page {
  min-height: 100vh;
  background: #f5f7fa;
}

.el-main {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.post-card {
  margin-bottom: 20px;
}

.post-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 10px;
  color: #909399;
  font-size: 14px;
}

.post-actions {
  margin-top: 15px;
}
</style>






