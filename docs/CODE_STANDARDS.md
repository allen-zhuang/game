# 代码规范

## 1. 语言标准

### 1.1 编程语言
- 主语言：TypeScript
- 兼容：JavaScript（仅用于旧项目维护）

### 1.2 TypeScript 配置
- 严格模式：`strict: true`
- 目标版本：ESNext
- 模块系统：ESModules

## 2. 代码风格

### 2.1 工具链
- ESLint：代码检查
- Prettier：代码格式化

### 2.2 命名规范

| 类型 | 规则 | 示例 |
|------|------|------|
| 变量 | 小驼峰 | `playerScore`, `gameState` |
| 常量 | 全大写+下划线 | `MAX_HEALTH`, `CONFIG_PATH` |
| 函数 | 小驼峰 | `calculateDamage()`, `renderScene()` |
| 类 | 大驼峰 | `GameManager`, `CardDeck` |
| 接口 | 大驼峰+I前缀 | `IGameState`, `ICardData` |
| 枚举 | 大驼峰 | `GameStatus`, `CardType` |
| 文件 | 小驼峰 | `game-manager.ts`, `card-deck.ts` |
| 目录 | 小驼峰 | `game-systems`, `ui-components` |

### 2.3 注释规范
- 使用 JSDoc 风格注释
- 函数/方法必须有注释说明参数和返回值
- 复杂逻辑必须有行注释

```typescript
/**
 * 计算伤害值
 * @param attack 攻击力
 * @param defense 防御力
 * @returns 最终伤害值
 */
function calculateDamage(attack: number, defense: number): number {
  const baseDamage = attack - defense * 0.5; // 防御力减免50%
  return Math.max(1, Math.floor(baseDamage));
}
```

### 2.4 提交信息规范
- 使用 Conventional Commits 格式
- 格式：`<type>(<scope>): <description>`

```
feat(game): 添加卡牌战斗系统
fix(ui): 修复按钮点击不响应
docs: 更新技术栈文档
refactor(core): 重构游戏状态管理
test: 添加单元测试用例
chore: 更新依赖版本
```

## 3. 目录结构

### 3.1 项目根目录
```
game/
├── src/                    # 源代码
│   ├── assets/             # 静态资源（图片、音频）
│   ├── components/         # 通用组件
│   ├── scenes/             # 游戏场景
│   ├── systems/            # 游戏系统（战斗、经济、成就）
│   ├── utils/              # 工具函数
│   ├── config/             # 配置文件
│   └── index.ts            # 入口文件
├── tests/                  # 测试文件
├── docs/                   # 文档
├── package.json
├── tsconfig.json
├── .eslintrc.js
└── .prettierrc
```

### 3.2 系统目录结构
```
systems/
├── battle/                 # 战斗系统
│   ├── BattleManager.ts
│   ├── CardSystem.ts
│   └── SkillSystem.ts
├── economy/                # 经济系统
│   ├── CurrencyManager.ts
│   └── ShopSystem.ts
├── achievement/            # 成就系统
│   └── AchievementManager.ts
└── save/                   # 存档系统
    └── SaveManager.ts
```

## 4. 编码原则

### 4.1 SOLID 原则
- 单一职责：每个类/函数只负责一件事
- 开闭原则：对扩展开放，对修改关闭
- 里氏替换：子类可以替换父类
- 接口隔离：使用小接口而非大接口
- 依赖倒置：依赖抽象而非具体实现

### 4.2 设计模式
- 状态模式：游戏状态管理
- 工厂模式：创建游戏对象
- 观察者模式：事件系统
- 单例模式：全局管理器

### 4.3 性能优化
- 避免频繁创建对象：使用对象池
- 优化渲染：减少Draw Call
- 合理使用缓存：避免重复计算

## 5. 安全规范

- 不要在前端存储敏感数据
- 使用服务端验证关键操作
- 避免使用eval()等危险函数
- 对用户输入进行校验和过滤
