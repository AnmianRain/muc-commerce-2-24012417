# 第8天学生项目：Flask数据看板强化

## 运行方法

```bash
python -m pip install -r requirements.txt
python validate_day08_environment.py
python app.py
```

浏览器访问 `http://127.0.0.1:5000`。

- 用户名：`student`
- 密码：`day07`

## 第8天学习目标

本项目承接第7天的电商数据看板。请在原有页面、登录和问答功能基础上，完成新的路由、JSON接口、参数处理、错误响应和测试。

登录后重点测试：`/dashboard`、`/assistant`、`/health`、`/api/metrics`和`/api/categories?category=Fashion`。

## 第8天核心TODO

- `TODO 8-1`：完成`/api/metrics`指标JSON接口；
- `TODO 8-2`：完成`/api/categories`的查询参数筛选；
- `TODO 8-3`：统一400错误JSON结构；
- `TODO 8-4`：检查数据服务返回值可被`jsonify`序列化；
- 为新增接口编写至少3条Flask测试。

## 提交方式

不要新建GitHub仓库。继续使用第7天的课程仓库，在其中新增`day08_flask_upgrade/`目录，或按教师指定的第8天目录提交。提交前运行：

```bash
python validate_day08_environment.py
python validate_day08_submission.py
git status
git add day08_flask_upgrade
git diff --cached
git commit -m "完成第8天Flask项目强化"
git push
```

不要提交`.venv/`、`__pycache__/`、`.env`、真实密钥或其他缓存文件。

## 学生信息

- 姓名：任嘉硕
- 学号：24012417
- 已完成路由或接口：
### 页面路由
1. `/login`：登录页面，接收表单账号密码，存入session
2. `/logout`：清空会话，退出登录
3. `/dashboard`：电商数据可视化看板，支持category查询参数筛选品类
4. `/assistant`：问答助手前端页面

### 业务API接口
1. `GET /health`：服务健康检测，无需登录，返回运行状态JSON
2. `POST /api/ask`：数据问答接口，接收JSON提问内容
3. `GET /api/metrics`：指标卡片数据接口（TODO 8-1），登录后访问
4. `GET /api/categories`：品类筛选数据接口（TODO 8-2），支持category传参筛选
- 测试文件：`tests/test_api.py`
- 尚未解决的问题：TODO
