---
title: "API 与框架迁移方法"
description: "API 与框架迁移方法：AI 辅助重构与迁移主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r01", "AI 辅助重构与迁移", "round/r05", "r05-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "Refactoring 官方目录 · https://refactoring.com/ · 2026-12 当前目录 · 核验日期：2026-12-16"
  - "Rust 官方书 · https://doc.rust-lang.org/book/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "CMake 官方文档 · https://cmake.org/documentation/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Git 文档 git-revert · https://git-scm.com/docs/git-revert · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/ · 2026-12 当前文档 · 核验日期：2026-12-16"
deepened_in_r05: 第2层R05
r05_inplace: true
---

# API 与框架迁移方法

「API 与框架迁移方法」要解决的问题不是多知道几个技巧，而是把大重构拆步、API/框架迁移、遗留代码理解、C→Rust、测试保护网与回滚变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **风险登记。** 从风险控制视角看，风险登记是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 面向重构前建立回归测试基线落地风险登记时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。
2. **行为保持。** 对初学者来说，行为保持是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 在替换已弃用的 HAL API的复核环节，行为保持通常对应一条可勾选的检查项和一个明确的证据存放位置。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
3. **小步提交。** 在兼容层设计的产出过程中，小步提交是必须显式记录的字段，而不是事后补一段总结。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 针对「API 与框架迁移方法」，小步提交首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
4. **依赖地图。** 围绕「API 与框架迁移方法」展开工作时，依赖地图应与AI 辅助重构与迁移的整体流程对齐，而不是临时加一道口头提醒。 把遗留代码理解相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 当需求发生变化时，依赖地图也是影响分析的入口：先看变更触及哪些约束与验收项。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
5. **构建系统迁移。** 把构建系统迁移沉淀为模板后，新人不必从零理解「API 与框架迁移方法」，照着字段填写并核对即可上手。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 在将 Python 2 脚本迁移到 Python 3里处理构建系统迁移时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。
6. **测试保护网。** 当团队同时处理兼容性矩阵与特性开关时，测试保护网帮助大家使用一致的术语、格式和验收口径。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 谈到测试保护网，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
7. **重构目标。** 「API 与框架迁移方法」中容易出现的问题，大多可以追溯到重构目标没有被写清、没有被检查或没有被归档。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 如果只把重构目标当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
8. **分步验收。** 把分步验收纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 当从 Makefile 迁移到 CMake涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 下次同类任务开始前先阅读依赖地图，确认上次的遗留项是否已经关闭。 学习「API 与框架迁移方法」时，不要只记住工具按钮，更要理解分步验收背后的原因：它让结果可追溯、可比较。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。

## 原理与操作框架

### 适用边界与前置条件
处理「API 与框架迁移方法」时，先把风险登记的合格标准写出来，再讨论用什么工具或模型去完成。团队推广「API 与框架迁移方法」时宜从一个小而完整的闭环开始：选一个真实任务，按把 Arduino 驱动迁移到 ESP-IDF的步骤走完计划、执行、验证与复盘，再用结果调整模板。关于易变信息，例如工具版本、模型能力、价格和许可证，页面只保留核验口径与日期，不把可能变化的数字写死；使用前应回到官方页面核对。

### 执行步骤
1. 界定范围：说明「API 与框架迁移方法」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 把 Arduino 驱动迁移到 ESP-IDF 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新迁移报告，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 风险登记 | 风险登记的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 行为保持 | 行为保持的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 小步提交 | 小步提交的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 依赖地图 | 依赖地图的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「API 与框架迁移方法」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 重构计划：API 与框架迁移方法

## 基线
- 现有测试命令：
- 基线性能/资源数据：

## 拆步
1. 加保护网（不改变行为）
2. 引入适配层
3. 迁移单个调用点并验证
4. 删除旧路径并跑全量回归

## 回滚
- 每步独立提交，可 revert；特性开关默认关闭。
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为迁移报告的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 文档与调用方是否同步更新
- [ ] 提交是否足够小且可回滚
- [ ] 风险登记是否逐项关闭
- [ ] 重构前是否有可重复的基线测试
- [ ] 兼容层是否有退出计划
- [ ] 每一步是否保持行为不变
- [ ] 对「API 与框架迁移方法」的每个结论标注来源、核验日期与适用版本
- [ ] 确认迁移报告已归档，且把 Arduino 驱动迁移到 ESP-IDF中的关键步骤可复现

## 常见误区与纠正

1. **误区：一次提交混合重构与功能变更。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：不设检查点无法回滚。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：迁移时同时升级工具链与库。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：只关注编译通过不做行为回归。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：重构范围不断扩大。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：C 到 Rust 模块迁移检查表](./r01-deepen-003-c-rust.md)
- 同模块关联：[遗留代码理解与依赖地图](./r01-004-topic.md)
- 同模块关联：[回滚策略与特性开关](./r01-008-rollback.md)
- 跨模块阅读：[MCP 协议与工具调用基础](../d09-mcp-agent-skills/r01-001-tools-tool-calling-mcp.md)
- 专栏入口：[agent 开发工作流](../workflow.mdx)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)

## 补充说明

从工程实践看，「API 与框架迁移方法」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Refactoring 官方目录：<https://refactoring.com/>（2026-12 当前目录；核验日期：2026-12-16）
- Rust 官方书：<https://doc.rust-lang.org/book/>（2026-12 当前版本；核验日期：2026-12-16）
- CMake 官方文档：<https://cmake.org/documentation/>（2026-12 当前版本；核验日期：2026-12-16）
- Git 文档 git-revert：<https://git-scm.com/docs/git-revert>（2026-12 当前版本；核验日期：2026-12-16）
- ESP-IDF 文档：<https://docs.espressif.com/projects/esp-idf/en/latest/>（2026-12 当前文档；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（AI 辅助重构与迁移 · D08-inplace-001）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「API 与框架迁移方法」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「把外置 AT 模组的 Wi-Fi/MQTT 逻辑迁移到 ESP-IDF/NCS 原生 API，保留状态机与验收；结合 无线 OTA…」追加 10 条可核验事实、8 条新要点、AT 指令迁移到原生 SDK 模板、反例与检查清单，并与 [R05 对应页](r05-001-migrate-at-to-sdk.md) 双向互链。

「API 与框架迁移方法」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D08-inplace-001）。 本页按 AT 指令迁移到原生 SDK 组织：验收命令为 `git diff --stat`，通过标准为「旧 AT 用例 100% 在新后端通过」，核验日期 2026-12-16；算例口径 种子 8198 示例：帧长 46 B、CRC16=0xFA26、RSSI -43 dBm、退避 8 s、输入约 1518 token/输出约 158 token（示例单价折算 USD 0.000645）。

### 输入与约束锚点：API 与框架迁移方法（D08-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D08-inplace-001 |
| 主题焦点 | 把外置 AT 模组的 Wi-Fi/MQTT 逻辑迁移到 ESP-IDF/NCS 原生 API，保留状态机与验收；结合 无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）… · 记录 D08-inplace-001 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D08-inplace-001 |
| 寄存器/环境/约束 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… · 记录 D08-inplace-001 |
| 主验证命令 | `git diff --stat` · 记录 D08-inplace-001 |
| 验收指标 | 旧 AT 用例 100% 在新后端通过 · 记录 D08-inplace-001 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D08-inplace-001 |

### 关键字段与命令速查表：API 与框架迁移方法（D08-inplace-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D08-inplace-001） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8198 示例：帧长 46 B、CRC16=0xFA26、RSSI -43 dBm、退避 8 s、输入约 1518 token/输出约 158 token（示例单价折算 USD 0.000645） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D08-inplace-001 的版本、链接与复查周期 |

### 核验事实列表（D08-inplace-001）

- **事实 1：** 先抽象 transport/事件接口，再并行实现 AT 与 SDK 两个后端，按同一状态机跑回归。（D08-inplace-001）
- **事实 2：** AT 命令错误处理（ERROR/+CME ERROR）对应 SDK 返回码与事件，建立映射表。（D08-inplace-001）
- **事实 3：** AT 的 +IPD 流式数据换成 socket/事件回调后，需保留分帧与背压逻辑。（D08-inplace-001）
- **事实 4：** 迁移顺序：配网→TCP 连接→MQTT→OTA，每步灰度并保留回退开关。（D08-inplace-001）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D08-inplace-001）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end() 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D08-inplace-001）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback() 才算确认，否则重启回滚。（D08-inplace-001）
- **事实 8：** esp_ota_get_state_partition() 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D08-inplace-001）
- **事实 9：** 把外置 AT 模组的 Wi-Fi/MQTT 逻辑迁移到 ESP-IDF/NCS 原生 API，保留状态机与验收：本页采用 无线 OTA 升级、签名与回滚 作为落地对象，示例值均标注条件（D08-inplace-001）
- **事实 10：** 种子 8182 示例：帧长 30 B、CRC16=0x5F16、RSSI -82 dBm、退避 4 s、输入约 1502 token/输出约 142 token（示例单价折算 USD 0.000621）（D08-inplace-001）

### 工程边界与上下文（D08-inplace-001）

对「API 与框架迁移方法」而言（D08-inplace-001），最省时间的顺序是先核对 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，再按 AT 指令迁移到原生 SDK 执行并保留 `git diff --stat` 的原始输出。（记录 S8182-6871/1） 操作时先读 ESP-IDF OTA 升级文档 的版本与章节，再对照本地 `git diff --stat` 输出；若结果不符，回到 esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 检查配置差异。（记录 S8182-6871/2）

在 D08-inplace-001 的核查（编号 S8182-6871）中，日志样例：E (5100) esp_https_ota: Server certificate validation failed。 把以下内容写入 D08-inplace-001 的复现记录：迁移后 keepalive/重连策略变化未回归（S8182-6871）。 把以下内容写入 D08-inplace-001 的复现记录：旧 AT 用例 100% 在新后端通过（S8182-6871）。

从 无线 OTA 升级、签名与回滚 的观测点出发，冻结 AT 版行为与测试用例/抓包基线；D08-inplace-001 的复跑结果记入 S8182-6871。 面向 无线 OTA 升级、签名与回滚，逐模块切换并跑回归/弱网测试；若偏差超阈值，按 D08-inplace-001 的步骤回退（S8182-6871）。 本页 S8182-6871 复算样例：0xFA26（CRC16）、46 B 载荷、-43 dBm、8 s、1518/158 token、USD 0.000645，记录于 D08-inplace-001。

事实依据来自 ESP-IDF OTA 升级文档 与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…（补充：见「API 与框架迁移方法」）。（记录 S8182-6871/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S8182-6871/4）

现场核对项（D08-inplace-001）：AT 命令错误处理（ERROR/+CME ERROR）对应 SDK 返回码与事件，建立映射表。（D08-inplace-001），同时保留 S8182-6871 的原始输出。 执行 AT 指令迁移到原生 SDK 时注意：迁移顺序：配网→TCP 连接→MQTT→OTA，每步灰度并保留回退开关。（D08-inplace-001）；最终由 D08-inplace-001 的清单核验（S8182-6871）。 工作底稿里应保留这一条：ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end() 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED（补充：见「API 与框架迁移方法」）。（D08-inplace-001）（D08-inplace-001 / S8182-6871）。 本页 D08-inplace-001 的种子算例（S8182-6871）：帧长 46 B、CRC16=0xFA26、RSSI -43 dBm、退避 8 s、输入约 1518 token/输出约 158 token（USD 0.000645）。

页面 D08-inplace-001 以 无线 OTA 升级、签名与回滚 为中心，不做范围外改动；主线 AT 指令迁移到原生 SDK，种子 8198 示例：帧长 46 B、CRC16=0xFA26、RSSI -43 dBm、退避 8 s、输入约 1518 token/输出约 158 token（示例单价折算 USD 0.000645）。（记录 S8182-6871/5） 本页 S8182-6871 复算样例：0xFA26（CRC16）、46 B 载荷、-43 dBm、8 s、1518/158 token、USD 0.000645，记录于 D08-inplace-001。 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「API 与框架迁移方法」）。（记录 S8182-6871/6）

本页证据要求写明：esp_ota_get_state_partition() 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED（补充：见「API 与框架迁移方法」）。（D08-inplace-001），并据此记录 S8182-6871。 在 无线 OTA 升级、签名与回滚 任务里，种子 8182 示例：帧长 30 B、CRC16=0x5F16、RSSI -82 dBm、退避 4 s、输入约 1502 token/输出约 142 token（示例单价折算 USD 0.000621）（D08-inplace-001），随后用 D08-inplace-001/S8182-6871 的记录对照预期。 工作底稿里应保留这一条：esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE（D08-inplace-001 / S8182-6871）（补充：见「API 与框架迁移方法」）。

### 操作要点（8 条）（D08-inplace-001）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `git diff --stat` 的退出码/摘要，再决定是否修改配置或代码。 记录 D08-inplace-001：对象 无线 OTA 升级、签名与回滚，方法 AT 指令迁移到原生 SDK，验收命令 `git diff --stat`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 migrate-at-to-sdk，来源锚点 ESP-IDF OTA 升级文档，算例/预算 种子 8198 示例：帧长 46 B、CRC16=0xFA26、RSSI -43 dBm、退避 8 s、输入约 1518 token/输出约 158 token（示例单价折算 USD 0.000645）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF OTA 升级文档 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D08-inplace-001：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `git diff --stat` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D08-inplace-001：先执行 `git diff --stat` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 旧 AT 用例 100% 在新后端通过 与异常路径；保留 `git diff --stat` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D08-inplace-001）：旧 AT 用例 100% 在新后端通过；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：迁移后 keepalive/重连策略变化未回归；次级风险：AT 错误码语义丢失。两者都应写成反例/失败注入并加入回归集。 反例记录（D08-inplace-001）：迁移后 keepalive/重连策略变化未回归；次级风险 AT 错误码语义丢失。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D08-inplace-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D08-inplace-001）：下次重跑 `git diff --stat`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D08-inplace-001）

以下命令按 无线 OTA 升级、签名与回滚 与 AT 指令迁移到原生 SDK 的路径改写后执行，输出与版本需保存到证据目录（记录 D08-inplace-001）（补充：见「API 与框架迁移方法」）。

```bash
git diff --stat
pytest tests/network -q
idf.py -p /dev/ttyUSB0 monitor
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 8198 示例：帧长 46 B、CRC16=0xFA26、RSSI -43 dBm、退避 8 s、输入约 1518 token/输出约 158 token（示例单价折算 USD 0.000645）
sha256sum evidence_D08-inplace-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D08-inplace-001）

```json
{
  "topic": "migrate-at-to-sdk",
  "domain": "ota-update",
  "steps": [
    "冻结 AT 版行为与测试用例/抓包基线。",
    "抽出网络适配层接口，实现 SDK 后端。"
  ],
  "checks": [
    "旧 AT 用例 100% 在新后端通过",
    "弱网/重连指标不退化",
    "错误码映射有文档和单测"
  ],
  "source": "ESP-IDF OTA 升级文档",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D08-inplace-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「API 与框架迁移方法」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「API 与框架迁移方法」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「API 与框架迁移方法」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「API 与框架迁移方法」核对：旧 AT 用例 100% 在新后端通过 | 是否满足「旧 AT 用例 100% 在新后端通过」 | 命令 `git diff --stat` 输出/日志 | 通过 / 需复核（D08-inplace-001） |
| 检查维度 5 | 「API 与框架迁移方法」核对：弱网/重连指标不退化 | 是否满足「弱网/重连指标不退化」 | 命令 `git diff --stat` 输出/日志 | 通过 / 需复核（D08-inplace-001） |

## token/重试预算表（D08-inplace-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1518 token / 输出约 158 token | 按示例单价折算 USD 0.000645；种子 8198 示例：帧长 46 B、CRC16=0xFA26、RSSI -43 dBm、退避 8 s、输入约 1518 token/输出约 158 token（示例单价折算 USD 0.000645） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -43 dBm，帧长 46 B，CRC16=0xFA26 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D08-inplace-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 反模式提醒（D08-inplace-001）

- **误区 1：** 把「迁移后 keepalive/重连策略变化未回归」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D08-inplace-001）。 纠正：AT 错误码语义丢失（记录 D08-inplace-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档 的适用版本/章节需与 无线 OTA 升级、签名与回滚 匹配（D08-inplace-001）。 纠正：流式数据分帧被破坏（记录 D08-inplace-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AT 错误码语义丢失，必须保留失败输出与 diff（D08-inplace-001）。 纠正：一次性删除旧实现无法回滚（记录 D08-inplace-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8198 示例：帧长 46 B、CRC16=0xFA26、RSSI -43 dBm、退避 8 s、输入约 1518 token/输出约 158 token（示例单价折算 USD 0.000645） 仅作口径说明，上板需仪器与环境记录（D08-inplace-001）。 纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D08-inplace-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D08-inplace-001）。 纠正：HTTPS 服务器证书/时间校验失败（记录 D08-inplace-001）。

### 放行检查（D08-inplace-001）

- [ ] 旧 AT 用例 100% 在新后端通过（D08-inplace-001）
- [ ] 弱网/重连指标不退化（D08-inplace-001）
- [ ] 错误码映射有文档和单测（D08-inplace-001）
- [ ] 可配置回退到旧后端（D08-inplace-001）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D08-inplace-001）
- [ ] 断网/断电注入后设备仍能回滚启动（D08-inplace-001）
- [ ] 已保存 `git diff --stat` 的原始输出、退出码与版本/日期（2026-12-16）（D08-inplace-001）
- [ ] 已核对 ESP-IDF OTA 升级文档 的适用版本/章节并标注来源（D08-inplace-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D08-inplace-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D08-inplace-001）

### 延伸阅读（D08-inplace-001）

- R05 对应新增页：[r05-001-migrate-at-to-sdk.md](r05-001-migrate-at-to-sdk.md)
- 跨模块阅读 D11：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)

### 引用来源与核验（D08-inplace-001）

以下来源用于「API 与框架迁移方法」R05 原位补充的口径核对（记录 D08-inplace-001），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-inplace-001）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-inplace-001）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-inplace-001）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-inplace-001）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-inplace-001）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-inplace-001）
