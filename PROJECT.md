# 项目说明 · study-wiki 工作区

> **一句话：本工作区改的是线上站点 `https://study.chennet.dpdns.org`，不是另起独立新站。本层九科内容已深度合并进原站 Docusaurus 文档体系，不再有单独的 `/wiki/` 子路径。**

## 一、线上站点结构（本工作区的修改对象）

| 项 | 路径 / 地址 |
| --- | --- |
| 线上站点 | <https://study.chennet.dpdns.org>（原站「chennet 的学习站」） |
| 原站 Docusaurus 源码 | `/opt/study-wiki/app`（后台编辑内容后执行 `npm run build` 构建） |
| 线上静态产物 | `/opt/study-wiki/www`（nginx root） |
| nginx vhost | `/etc/nginx/conf.d/study.chennet.conf` |
| 后台 | <https://study.chennet.dpdns.org/admin/>（反代 127.0.0.1:8097） |
| 发布脚本 | `/opt/study-wiki/publish.sh <build 目录>`（原子替换 + 预压缩 + 重载 nginx + 自检） |
| 预压缩脚本 | `/opt/study-wiki/precompress.sh` |

原站原有内容全部保留：`docs/hardware`、`docs/software`、`docs/chips`、`docs/course`、`docs/quickstart`、`docs/reference`、`docs/ai-coding`，以及原本就有的 `docs/subjects/{math,physics,chemistry}`。

## 二、本工作区内容与原站的深度合并方式

本层 R01–R20 内容已**直接转换为原站 Docusaurus 文档**，合并进原站现有目录与导航（没有单独的静态子站或 `/wiki/` 路径）：

| 工作区来源 | 合并到原站的位置 | 线上访问路径 |
| --- | --- | --- |
| `subjects/yuwen` | `docs/subjects/chinese/` | `/docs/subjects/chinese/` |
| `subjects/shuxue` | `docs/subjects/math/`（并入原有数学目录） | `/docs/subjects/math/`，全轮次索引 `/docs/subjects/math/wiki-index/` |
| `subjects/yingyu` | `docs/subjects/english/` | `/docs/subjects/english/` |
| `subjects/wuli` | `docs/subjects/physics/`（并入原有物理目录） | `/docs/subjects/physics/`，全轮次索引 `/docs/subjects/physics/wiki-index/` |
| `subjects/huaxue` | `docs/subjects/chemistry/`（并入原有化学目录） | `/docs/subjects/chemistry/`，全轮次索引 `/docs/subjects/chemistry/wiki-index/` |
| `subjects/shengwu` | `docs/subjects/biology/` | `/docs/subjects/biology/` |
| `subjects/lishi` | `docs/subjects/history/` | `/docs/subjects/history/` |
| `subjects/dili` | `docs/subjects/geography/` | `/docs/subjects/geography/` |
| `subjects/zhengzhi` | `docs/subjects/politics/` | `/docs/subjects/politics/` |
| `cheatsheets/<科>`、`cheatsheets/topics` | `docs/cheatsheets/<映射后的科>`、`docs/cheatsheets/topics/` | `/docs/cheatsheets/`（含总目录） |

同时修改的原站文件（均为增量/入口改动）：

- `docusaurus.config.ts`：学科导航扩展为九科；`markdown.format: 'detect'`（`.md` 用 CommonMark，原 `.mdx` 保持 MDX）；`future.faster` 构建内存配置。
- `sidebars.ts`：学科侧栏加入六科索引与三门全轮次索引；速查表侧栏加入「九科速查表目录」。
- `docs/subjects/index.mdx`、`docs/subjects/{math,physics,chemistry}/index.mdx`：加入九科入口与全轮次索引链接。

合并脚本已留在 `tools/deep_merge_to_site.py`（从工作区 `subjects/`、`cheatsheets/` 重新生成并写入指定的原站目录，含链接映射与校验，可重复执行）。

## 三、构建与部署（重要）

原站 `npm run build` 现在要处理 **约 7800 篇新增文档**，非常吃内存/时间：

- 本机已创建并启用 `/swapfile`（8G swap）。完整构建峰值约 7.1G Node 内存 + 5.4G swap，耗时约 **2 小时**；构建前不要停用 swap。
- 不要随意重跑全量构建；如只改了 `docs/` 少量内容并需上线，预留足够时间。
- 构建命令与发布：

```bash
cd /opt/study-wiki/app
npm run build
sh /opt/study-wiki/publish.sh /opt/study-wiki/app/build
```

- 如果工作区 `subjects/`/`cheatsheets/` 有更新，先重新合并进原站：

```bash
python3 /root/project/study-wiki/tools/deep_merge_to_site.py /opt/study-wiki/app
# 然后按上面命令构建发布
```

- 备份：发布前先备份原 `www`（示例：`tar czf /tmp/opencode/study-wiki-deploy/www-backup-$(date +%Y%m%d-%H%M%S).tar.gz -C /opt/study-wiki www`）。注意当前线上 `www` 约 773M。
- 不要修改 nginx 的 `/admin/` 反代与其他 vhost；改 nginx 配置先 `nginx -t` 再 `systemctl reload nginx`。
- 本工作区自己那套 `scripts/build.sh` 仍可生成独立 `build/` 用于本地校验，但**不要**用它直接覆盖线上站点目录。

## 四、代码仓库（已深度合并进原 `main`）

- GitHub：`chq201019/study-wiki`，`main` 分支
- 本机 Gitea：`chq/study-wiki`，`main` 分支
- 当前合并提交：`66cd21c58f5051ae6bb71a83610ce088c4826644`（在原有 `main` 历史上增量提交）
- `main` 中现在包含：原站全部源码 + `docs/subjects/`（九科，含新增 7839 个 `.md` 文档）+ `docs/cheatsheets/`（2266 张速查表 + 目录）+ `docusaurus.config.ts` / `sidebars.ts` / `docs/subjects/index.mdx` 的入口与构建配置改动；**没有**单独的 `static/wiki/` 或 `study-wiki/` 目录，原站既有文件保持完整。

## 五、远端与本机约定

- 全部操作在本机执行，不跨主机分派。
- 凭据：本机 Gitea 访问令牌在 `/root/gitea-admin.txt`（不要写入文档或提交），GitHub 使用本机已登录的 `gh` CLI。
- 本工作区目录：`/root/project/study-wiki`。
- 本机保留的旧站点备份：`/tmp/opencode/study-wiki-deploy/www-backup-20261215-220039.tar.gz`（合并前原站）。
