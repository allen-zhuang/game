# 技术栈文档

## 1. 核心引擎

### 1.1 游戏引擎
- **推荐**: Cocos Creator 3.x
- **版本**: 3.8.0+
- **理由**:
  - 小程序平台原生支持
  - TypeScript 友好
  - 多平台一键导出
  - 社区活跃，资源丰富

### 1.2 备选方案
| 引擎 | 适用场景 | 优缺点 |
|------|----------|--------|
| LayaAir | 2D游戏 | 轻量，但3D能力较弱 |
| PixiJS | 2D游戏 | 灵活，但需要自己搭建框架 |
| Unity | 3D游戏 | 功能强，但小程序导出复杂 |

## 2. 编程语言

### 2.1 主语言
- **TypeScript**: 首选
  - 类型安全
  - 现代语法
  - 与Cocos Creator深度集成

### 2.2 兼容性
- **JavaScript**: 旧项目维护兼容

## 3. 目标平台

### 3.1 核心平台
| 平台 | 优先级 | 特点 |
|------|--------|------|
| 微信小程序 | P0 | 用户基数最大，生态成熟 |
| 抖音小程序 | P1 | 短视频流量加持 |
| 支付宝小程序 | P2 | 支付能力强 |

### 3.2 平台适配策略
- 共享核心代码
- 平台特定逻辑分离
- 使用条件编译处理差异

## 4. 开发工具

### 4.1 IDE
- **VS Code**: 主编辑器
- **Cocos Creator Editor**: 游戏编辑器

### 4.2 插件推荐
| 插件 | 用途 | 安装命令 |
|------|------|----------|
| ESLint | 代码检查 | `npm install eslint --save-dev` |
| Prettier | 代码格式化 | `npm install prettier --save-dev` |
| TypeScript | 类型支持 | `npm install typescript --save-dev` |
| Jest | 单元测试 | `npm install jest --save-dev` |
| ts-jest | Jest TypeScript支持 | `npm install ts-jest --save-dev` |

### 4.3 VS Code 扩展
- ESLint
- Prettier - Code formatter
- TypeScript and JavaScript Language Features
- Cocos Creator Snippets
- GitLens

## 5. 构建工具

### 5.1 构建系统
- **Cocos Creator Build**: 游戏构建
- **npm scripts**: 辅助脚本

### 5.2 脚本示例
```json
{
  "scripts": {
    "build:wechat": "cocos build -p wechatgame",
    "build:douyin": "cocos build -p douyin",
    "lint": "eslint src/",
    "test": "jest",
    "format": "prettier --write src/"
  }
}
```

## 6. 第三方库

### 6.1 状态管理
- **Pinia**: 轻量级状态管理（备选）
- **自研状态机**: 游戏专用状态管理

### 6.2 数据存储
- **LocalStorage**: 本地存储
- **微信云开发**: 云端存储
- **Firebase**: 跨平台云端存储

### 6.3 网络请求
- **axios**: HTTP客户端
- **微信wx.request**: 微信平台

### 6.4 动画库
- **Cocos Creator Animation**: 内置动画系统
- **Tween.js**: 补间动画

## 7. 测试工具

### 7.1 单元测试
- **Jest**: 测试框架
- **ts-jest**: TypeScript支持

### 7.2 集成测试
- **Playwright**: 端到端测试

### 7.3 测试覆盖率
- **Istanbul**: 覆盖率报告

## 8. 部署工具

### 8.1 小程序发布
- **微信开发者工具**: 微信小程序上传
- **抖音开发者工具**: 抖音小程序上传

### 8.2 版本管理
- **Git**: 代码版本控制
- **GitHub**: 代码托管

## 9. 监控与分析

### 9.1 性能监控
- **微信开发者工具**: 性能分析
- **Chrome DevTools**: 调试

### 9.2 用户分析
- **微信小程序数据分析**: 用户行为分析
- **GrowingIO**: 第三方数据分析

### 9.3 错误监控
- **Sentry**: 错误追踪
- **微信小程序错误日志**: 平台自带

## 10. 开发环境配置

### 10.1 Node.js
- **版本**: 18.x LTS
- **安装**: 使用nvm管理版本

### 10.2 npm/pnpm
- **pnpm**: 推荐包管理器
- **配置**: 私有仓库、镜像源

### 10.3 环境变量
```bash
# .env
NODE_ENV=development
GAME_API_URL=http://localhost:3000
WECHAT_APP_ID=your_app_id
DOUYIN_APP_ID=your_app_id
```

## 11. 性能优化工具

### 11.1 渲染优化
- **Draw Call优化**: 合批处理
- **纹理压缩**: 降低内存占用

### 11.2 代码优化
- **Tree Shaking**: 移除无用代码
- **Code Splitting**: 按需加载

### 11.3 资源优化
- **资源压缩**: 图片、音频压缩
- **资源预加载**: 按需加载资源
