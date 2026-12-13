# 第 9 轮 · 发布上线记录（step 7）

- 执行时间：2026-12-13 18:07 ~ 18:22（+08:00）
- 工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`，分支 `kettu/session-c92b70`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-009.json --message "第 9 轮：校验四页事实、扩写三页、新开工业现场总线与 LoRa"`
- 退出码：0（`PUBLISH_EXIT=0`）
- 结论：**已发布**

## 1. publish 内部五步的实测结果

| 步骤 | 结果 | 证据 |
| --- | --- | --- |
| 门禁 | 13 页，错误 0，告警 1，exit 0 | 唯一告警 `docs/hardware/boards/stm/l4.mdx` description 164 字（基线存量，复核步骤已判定不阻断） |
| 构建 | `[SUCCESS]`，postbuild 正常 | `build/docs/**/index.html` = 697，与 docs 下 697 个 `.mdx` 一致（上一轮 693，本轮 +4） |
| git 提交/推送 | `03e0016..47adae2  main -> main` | 12 个第 9 轮提交一次性推到 `origin/main` |
| 服务器部署 | `DEPLOY_OK` | 打包 7.92 MB，上传 1.0 s，服务器 `npm run build` 成功，`publish.sh` 预压缩 1585 文件、161 MB，重载 nginx，自检首页 200 |
| 线上抽检（publish 内） | 13/13 全部 200 | 见下表 |

## 2. 线上抽检（独立复跑，不只依赖 publish 的输出）

`https://study.chennet.dpdns.org` + 下列路径，同时校验正文关键词命中：

| 路径 | 状态 | 正文命中 |
| --- | --- | --- |
| `/docs/hardware/fieldbus/` | 200 | 现场总线、RS-485 |
| `/docs/hardware/fieldbus/01-rs485` | 200 | SLLA070、共模 |
| `/docs/hardware/fieldbus/02-modbus` | 200 | CRC16、功能码 |
| `/docs/hardware/rf/05-lora` | 200 | 扩频因子、SX1262 |
| `/docs/hardware/rf` | 200 | 五页（Q-rf-index 的计数已生效） |
| `/docs/hardware` | 200 | 六个横向专题、工业现场总线（Q-hardware-index 已生效） |
| `/docs/hardware/boards/mcu/atmega328p` | 200 | DS40002061B（V 线改的文档号） |
| `/docs/hardware/boards/esp/esp32-s2` | 200 | GPIO46、口径（12 位取舍段） |
| `/docs/hardware/boards/stm/l4` | 200 | STM32L476、Stop2 |
| `/docs/hardware/boards/mcu/msp430` | 200 | UCA0RXD、LPM3 |
| `/docs/course/l1-hardware/03-minimum-system` | 200 | CHIP_PU |
| `/docs/chips/stm32/first-project` | 200 | SystemClock_Config |
| `/docs/chips/stm32/from-esp32` | 200 | IRAM_ATTR |

随机路径 404：`/docs/hardware/fieldbus/99-no-such-page` → 404；`/docs/no-such-section-abc123` → 404。

## 3. 服务器状态

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`。
- `systemctl list-units` 中 `nginx.service` 与 `study-admin.service` 均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 12月13日 18:19（本轮发布时刻），`www/docs` 下 `index.html` = 697。
- 本轮两个新产物在服务器上的时间戳：`www/docs/hardware/fieldbus/index.html` 18:12、`www/docs/hardware/rf/05-lora/index.html` 18:13。

## 4. git 状态

- 本轮发布提交：`47adae2`（12 个第 9 轮提交的最后一个是复核记录）。
- publish 收尾的台账提交：`6bae3cf`（`_ops/wiki_state.json`，+65/−42）。
- `origin/main` = `6bae3cf` = 本地 `main` = 本分支 HEAD；`git status --porcelain` 为空。
- 说明：工作区在 `kettu/session-c92b70` 分支，而 publish 内部固定 `git push origin main`。因此发布前先把本地 `main` 快进到分支头（`git -C D:\项目\study_wiki merge --ff-only kettu/session-c92b70`，无 merge commit），publish 的 push 才能真正把本轮内容送上 `origin/main`；publish 末尾的台账提交产生在 push 之后，故再补推一次（`47adae2..6bae3cf  main -> main`）。

## 5. 环境适配（唯一一处非原样调用）

`_ops/` 只把 PIPELINE / WRITING_SPEC / pipeline.mjs / gaps.mjs / wiki_state.json / rounds 纳入 git，所以本 worktree 的 `_ops` 里没有 `deploy.py` 与 `sshlib.py`（凭据文件只在主工作区 `D:\项目\study_wiki\_ops`）。

处理方式：在本 worktree 新建 `_ops/deploy.py` 作为薄封装（不入库，`_ops/*` 被 .gitignore 忽略）：

- 把主工作区的 `_ops` 加进 `sys.path` 后 `import deploy`，复用原部署逻辑，**不复制凭据文件**；
- 只把该模块的 `ROOT` 改成本 worktree，保证打包上传的是本轮内容（主工作区的 `docs/` 里有若干未跟踪的导出文件，直接以它为 ROOT 会把它们带上服务器）；
- 其余行为（INCLUDE 列表、SFTP 上传、服务器构建、`publish.sh` 原子发布、抽检）完全沿用原脚本。

副作用检查：`git ls-files _ops/deploy.py` 为空，发布提交里只含 `_ops/wiki_state.json`。

## 6. 台账修正（publish 之后补齐的两处）

publish 只更新「已存在于台账」的页面，而本轮 4 个新页尚未 seed，若不管，第 8 步 `record` 会因 `if (!p) continue` 静默丢掉这 4 页。因此：

1. `node _ops/pipeline.mjs seed` → 697 页（新增 4），backlog 5 项；
2. 把 4 个新页标为 `status=created / lane=E2 / round=9 / last_edited=2026-12-13`；
3. 把 `rounds[9].commit` 由 publish 当时抓到的 `47adae2` 更正为真实发布提交 `6bae3cf`。

修正后台账：697 页，baseline 445 / expanded 13 / verified 24 / polished 190 / created 25；含 TODO 页 0。

## 7. 留给下一步（回写台账 / 交接）

- `_ops/rounds/round-009.result.json` 尚未生成，第 8 步 `record` 用它写入每页 lines / claims / fixes / sources；4 个新页已在台账中，不会再被跳过。
- 观察项（不阻断，与前几步口径一致）：`l4.mdx` description 164 字（阈值 160，全站同类 13 页）；E1 三页非空行 244/236/242，过 ≥200 硬线但低于 280 目标，可在后续轮次继续补。
- 主工作区 `D:\项目\study_wiki\docs\` 下有 4 个未跟踪的导出文件（`测试文档.md`、三份「第 9 轮选页与选题（study_wiki）」），不属于本轮产物、未提交；若日后从主工作区直接部署，需先清理，否则会被打进 `docs/`。
