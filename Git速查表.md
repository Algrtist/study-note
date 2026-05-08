# Git 操作速查表

## 工作区三区域

| 区域 | 说明 |
|---|---|
| 工作目录 | 正在编辑的文件 |
| 暂存区 (Index) | `git add` 后的快照候选 |
| 本地仓库 | `git commit` 后永久保存 |

---

## 创建 / 克隆仓库

| 命令 | 说明 |
|---|---|
| `git init` | 在当前目录初始化仓库 |
| `git clone <url>` | 克隆远程仓库到本地 |
| `git clone <url> <dir>` | 克隆到指定目录 |

---

## 查看状态与差异

| 命令 | 说明 |
|---|---|
| `git status` | 查看工作区 + 暂存区状态 |
| `git status -s` | 简洁模式 |
| `git diff` | 工作区 vs 暂存区 |
| `git diff --staged` | 暂存区 vs 最新提交 |
| `git diff HEAD` | 工作区 vs 最新提交 |
| `git diff <a> <b>` | 比较两个分支/提交 |

---

## 暂存与提交

| 命令 | 说明 |
|---|---|
| `git add <file>` | 将文件加入暂存区 |
| `git add .` | 暂存当前目录所有改动 |
| `git add -A` | 暂存仓库所有改动 |
| `git add -p` | 交互式逐块暂存 |
| `git restore <file>` | 丢弃工作区改动（回到暂存区状态） |
| `git restore --staged <file>` | 取消暂存（保留工作区改动） |
| `git commit -m "msg"` | 提交暂存区内容 |
| `git commit -a -m "msg"` | 跳过 add，提交所有已跟踪文件的改动 |
| `git commit --amend` | 修正最近一次提交（勿对已 push 的用） |

---

## 查看历史

| 命令 | 说明 |
|---|---|
| `git log` | 完整提交历史 |
| `git log --oneline` | 单行摘要 |
| `git log --oneline --graph --all` | 图形化全部分支 |
| `git log -p` | 显示每个提交的 diff |
| `git log -3` | 最近 3 条 |
| `git show <sha>` | 查看某次提交的详情 |
| `git blame <file>` | 逐行显示谁改了什么 |

---

## 分支操作

| 命令 | 说明 |
|---|---|
| `git branch` | 列出本地分支 |
| `git branch -r` | 列出远程分支 |
| `git branch -a` | 列出所有分支 |
| `git branch <name>` | 创建分支（不切换） |
| `git switch <name>` | 切换到已有分支 |
| `git switch -c <name>` | 创建并切换 |
| `git checkout <name>` | 切换分支（旧版） |
| `git checkout -b <name>` | 创建并切换（旧版） |
| `git merge <branch>` | 将指定分支合并到当前分支 |
| `git branch -d <name>` | 删除已合并的分支 |
| `git branch -D <name>` | 强制删除分支 |

---

## 远程协作

| 命令 | 说明 |
|---|---|
| `git remote -v` | 查看远程仓库列表 |
| `git remote add <name> <url>` | 添加远程仓库 |
| `git fetch` | 下载远程更新（不合并） |
| `git pull` | 下载远程更新并合并 (= fetch + merge) |
| `git pull --rebase` | 下载并以 rebase 方式合并 |
| `git push` | 推送当前分支到远程 |
| `git push -u origin <branch>` | 首次推送并建立追踪 |
| `git push origin --delete <branch>` | 删除远程分支 |

---

## 撤销操作

| 场景 | 命令 |
|---|---|
| 改错了，还没 add | `git restore <file>` |
| add 了但没 commit | `git restore --staged <file>` |
| commit 了但没 push（保留改动） | `git reset --soft HEAD~1` |
| commit 了但没 push（丢弃改动） | `git reset --hard HEAD~1` |
| 安全撤销已 push 的提交 | `git revert <sha>` |
| 恢复文件到某个版本 | `git restore --source=<sha> <file>` |
| 丢弃所有本地未提交的改动 | `git checkout .` |

---

## 暂存工作现场

| 命令 | 说明 |
|---|---|
| `git stash` | 暂存当前工作区改动 |
| `git stash save "msg"` | 带备注的暂存 |
| `git stash list` | 查看暂存列表 |
| `git stash pop` | 恢复最近一次暂存并删除记录 |
| `git stash apply` | 恢复但不删除记录 |
| `git stash drop` | 删除某次暂存 |
| `git stash clear` | 清空所有暂存 |

---

## 变基 (Rebase)

| 命令 | 说明 |
|---|---|
| `git rebase <branch>` | 将当前分支 rebase 到目标分支上 |
| `git rebase -i HEAD~3` | 交互式 rebase 最近 3 次提交（合并/编辑/删除） |
| `git rebase --continue` | 解决冲突后继续 |
| `git rebase --abort` | 放弃 rebase |

---

## 打标签

| 命令 | 说明 |
|---|---|
| `git tag` | 列出标签 |
| `git tag v1.0` | 在当前提交打轻量标签 |
| `git tag -a v1.0 -m "msg"` | 打附注标签 |
| `git push origin v1.0` | 推送单个标签 |
| `git push --tags` | 推送所有标签 |
| `git tag -d v1.0` | 删除本地标签 |

---

## 实用组合

```bash
# 把当前分支上的 3 个零散提交合并为 1 个再 push
git rebase -i HEAD~3

# 从历史中彻底删除一个文件
git filter-branch --index-filter "git rm --cached --ignore-unmatch 文件名" HEAD

# 查看某个文件在各版本间的变化
git log -p -- 文件名

# 找哪次提交引入了 bug（二分查找）
git bisect start
git bisect bad HEAD
git bisect good v1.0
# ... Git 会自动切换提交供你测试，用 git bisect good/bad 标记 ...
git bisect reset

# 当前分支带进某个文件但不要整个提交
git checkout <other-branch> -- <file>

# 把最后一次提交移到另一个分支上
git branch -c tmp          # 备份当前分支
git reset --hard HEAD~1    # 回退
git switch <target>        # 切到目标分支
git cherry-pick tmp        # 摘过去
git branch -D tmp          # 清理
```

---

## .gitignore 模板

```gitignore
# 依赖
node_modules/
venv/
__pycache__/

# 编译产物
dist/
build/
*.o
*.class

# IDE
.vscode/
.idea/

# 系统文件
.DS_Store
Thumbs.db

# 环境变量
.env
.env.local

# 日志
*.log
```
