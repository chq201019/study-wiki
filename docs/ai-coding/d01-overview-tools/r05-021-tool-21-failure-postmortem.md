---
title: "JetBrains AI Assistant 失败案例复盘核对表：版本、命令与数据边界"
description: "核验 JetBrains AI Assistant 在失败案例复盘上的事实与边界，并映射到无线 OTA 升级、签名与回滚调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "JetBrains AI 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "JetBrains AI 定价 · https://www.jetbrains.com/ai-ides/buy/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# JetBrains AI Assistant 失败案例复盘核对表：版本、命令与数据边界

「JetBrains AI Assistant 失败案例复盘核对表：版本、命令与数据边界」不假设读者已记住手册细节，因此把对象「JetBrains AI Assistant（无线 OTA 升级、签名与回滚场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-021）。本页按失败案例复盘组织：验收命令为 `Alt+Enter 触发 AI Actions`，通过标准为「核验 JetBrains AI Assistant 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 3046 示例：帧长 54 B、CRC16=0xF006、RSSI -61 dBm、退避 2 s、输入约 566 token/输出约 286 token（示例单价折算 USD 0.000513）。

## 场景锚点与输入事实：JetBrains AI Assista…（D01-new-021）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | JetBrains AI Assistant（无线 OTA 升级、签名与回滚场景） · 记录 D01-new-021 |
| 主题焦点 | 核验 JetBrains AI Assistant 在失败案例复盘上的事实与边界，并映射到无线 OTA 升级、签名与回滚调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期… · 记录 D01-new-021 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D01-new-021 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D01-new-021 |
| 主验证命令 | `Alt+Enter 触发 AI Actions` · 记录 D01-new-021 |
| 验收指标 | 核验 JetBrains AI Assistant 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-021 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D01-new-021 |

## 协议参数与错误码速查：JetBrains AI Assistant…（D01-new-021）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D01-new-021） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3046 示例：帧长 54 B、CRC16=0xF006、RSSI -61 dBm、退避 2 s、输入约 566 token/输出约 286 token（示例单价折算 USD 0.000513） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-021 的版本、链接与复查周期 |

## 本页事实清单（D01-new-021）

- **事实 1：** 工具身份：JetBrains AI Assistant 属于IDE 内置 AI 助手，厂商 JetBrains，适用版本 2026-12 当前版本（D01-new-021）
- **事实 2：** 计费事实：随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额/credits 计，超出按官网说明。（D01-new-021）
- **事实 3：** 许可事实：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发。（D01-new-021）
- **事实 4：** 数据条款：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款，企业可禁用云端功能。（D01-new-021）
- **事实 5：** 上下文限制：上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化。（D01-new-021）
- **事实 6：** 平台与模型：IntelliJ IDEA、PyCharm、CLion、GoLand、WebStorm、Rider 等全系 IDE；支持本地模型与 OpenAI 兼容端点。（D01-new-021）
- **事实 7：** 命令示例：`Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键 Alt+0；右键 Code With AI；设置中配置 Providers & Models。`（D01-new-021）
- **事实 8：** 权限与沙箱：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能、限制第三方模型与代理设置。（D01-new-021）
- **事实 9：** 补充能力与网络调试映射：支持 AI Chat、Code Completion、Explain/Refactor、Commit message 生成与 Junie 代理；可挂接 MCP 服务器。；本页角度失败案例复盘，场景无线 OTA 升级、签名与回滚（D01-new-021）
- **事实 10：** 官方来源：JetBrains AI 文档 https://www.jetbrains.com/help/ai-assistant/；核验日期 2026-12-16（D01-new-021）

## 场景拆解与工程边界：JetBrains AI Assista…（D01-new-021）

D01-new-021 把「JetBrains AI Assistant 失败案例复盘核对表：版本、命令与数据边界」当作可验证工程：对象 JetBrains AI Assistant（无线 OTA 升级、签名与回滚场景），方法失败案例复盘，预算口径种子 3046 示例：帧长 54 B、CRC16=0xF006、RSSI -61 dBm、退避 2 s、输入约 566 token/输出约 286 token（示例单价折算 USD 0.000513）。（记录 S3046-7426/1） 执行顺序采用单变量：先记录基线 `Alt+Enter 触发 AI Actions`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S3046-7426/2）

在 D01-new-021 的证据表中补一行：补充能力与网络调试映射：支持 AI Chat、Code Completion、Explain/Refactor、Commit message 生成与 Junie 代理；可挂接 MCP 服务器。；本页角度失败案例复盘，场景无线 OTA 升级、签名与回滚（D01-new-021）（编号 S3046-7426）。复核清单第 D01-new-021 项：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间（编号 S3046-7426）。本页证据要求写明：HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启，并据此记录 S3046-7426。

从风险控制角度，HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查；在 D01-new-021 中把它写成失败注入或回归用例（S3046-7426）。结合失败案例复盘，典型故障现象：写到 99% 重启后仍运行旧版本；若与预期不符，按 S3046-7426 回到原始证据定位（D01-new-021）。本页 S3046-7426 复算样例：0xF006（CRC16）、54 B 载荷、-61 dBm、2 s、566/286 token、USD 0.000513，记录于 D01-new-021（补充：见「JetBrains AI Assistant 失败案例复盘核对表：版本、命令与数据边界」）。

关键参数包括 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，寄存器/协议字段涉及 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「JetBrains AI Assistant 失败案例复盘核对表：版本、命令与数据边界」）。（记录 S3046-7426/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S3046-7426/4）

在 D01-new-021 的核查（编号 S3046-7426）中，日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff。面向无线 OTA 升级、签名与回滚的交叉验证：日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB，与 S3046-7426 对应的日志/抓包时间窗一并归档（D01-new-021）。工作底稿里应保留这一条：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI…（D01-new-021 / S3046-7426）。本页 S3046-7426 复算样例：0xF006（CRC16）、54 B 载荷、-61 dBm、2 s、566/286 token、USD 0.000513，记录于 D01-new-021（补充：见「JetBrains AI Assistant 失败案例复盘核对表：版本、命令与数据边界」）。

面向无线 OTA 升级、签名与回滚的「JetBrains AI Assistant 失败案例复盘核对表：版本、命令与数据边界」（D01-new-021）：先列失败案例复盘的输入/输出与判定阈值，再运行 `Alt+Enter 触发 AI Actions` 对照结果。（记录 S3046-7426/5） 记录 D01-new-021/S3046-7426 的示例参数：54 B 帧、0xF006 校验、-61 dBm、2 s 退避、566/286 token（USD 0.000513）。验收以「核验 JetBrains AI Assistant 官方价格/版本/许可/数据条款（2026-12-16）」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「JetBrains AI Assistant 失败案例复盘核对表：版本、命令与数据边界」）。（记录 S3046-7426/6）

复核 D01-new-021 时逐字确认：把工具默认权限当最小授权，未审查外发与记录（S3046-7426）。另一条可核验信息：规则文件/配置与当前版本字段一致；它决定无线 OTA 升级、签名与回滚的排错顺序与回退点（D01-new-021 / S3046-7426）。在 D01-new-021 的证据表中补一行：抓包/日志输出脱敏且不含 token 或密码（编号 S3046-7426）。

## 落地步骤要点（8 条）（D01-new-021）

1. **范围与完成定义。** 处理「JetBrains AI Assistant 失败案例复盘核对表：版本、命令与数据边界」时先固定完成定义：以 `Alt+Enter 触发 AI Actions` 复跑并满足「核验 JetBrains AI Assistant 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 JetBrains AI Assistant（无线 OTA 升级、签名与回滚场景），不顺手修改无关模块。记录 D01-new-021：对象 JetBrains AI Assistant（无线 OTA 升级、签名与回滚场景），方法失败案例复盘，验收命令 `Alt+Enter 触发 AI Actions`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 JetBrains AI 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-21-failure-postmortem，来源锚点 JetBrains AI 文档，算例/预算种子 3046 示例：帧长 54 B、CRC16=0xF006、RSSI -61 dBm、退避 2 s、输入约 566 token/输出约 286 token（示例单价折算 USD 0.000513）。
3. **事实参数与口径。** 引用官方来源 JetBrains AI 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D01-new-021：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `Alt+Enter 触发 AI Actions` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D01-new-021：先执行 `Alt+Enter 触发 AI Actions` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D01-new-021）：核验 JetBrains AI Assistant 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能…；次级风险：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains…。两者都应写成反例/失败注入并加入回归集。反例记录（D01-new-021）：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能…；次级风险默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains…。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D01-new-021）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `Alt+Enter 触发 AI Actions` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D01-new-021）：下次重跑 `Alt+Enter 触发 AI Actions`，更新来源日期与遗留项清单。

## 可执行示例与模板（D01-new-021）

以下命令按无线 OTA 升级、签名与回滚与失败案例复盘的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-021）（补充：见「JetBrains AI Assistant 失败案例复盘核对表：版本、命令与数据边界」）。

```bash
Alt+Enter 触发 AI Actions
AI Assistant 工具窗快捷键 Alt+0
右键 Code With AI
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
# 证据保存与校验：种子 3046 示例：帧长 54 B、CRC16=0xF006、RSSI -61 dBm、退避 2 s、输入约 566 token/输出约 286 token（示例单价折算 USD 0.000513）
sha256sum evidence_D01-new-021.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-021）

```json
{
  "tool": "JetBrains AI Assistant",
  "version": "2026-12 当前版本",
  "aspect": "失败案例复盘",
  "price_reviewed_at": "2026-12-16",
  "permission": "本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能、限制第三方模型与代理设置。",
  "data_terms": "默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款，企业可禁用云端功能。",
  "limit": "上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化。"
}
```

## 证据与判定表（D01-new-021）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「JetBrains AI Assistant…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「JetBrains AI Assistant…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「JetBrains AI Assistant…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「JetBrains AI Assistant…」核对：核验 JetBrains AI Assistant 官方价格/版本… | 是否满足「核验 JetBrains AI Assistant 官方价格/版本/许可/数据条款…」 | 命令 `Alt+Enter 触发 AI Actions` 输出/日志 | 通过 / 需复核（D01-new-021） |
| 检查维度 5 | 「JetBrains AI Assistant…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `Alt+Enter 触发 AI Actions` 输出/日志 | 通过 / 需复核（D01-new-021） |

## 预算、重试与时间口径（D01-new-021）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 566 token / 输出约 286 token | 按示例单价折算 USD 0.000513；种子 3046 示例：帧长 54 B、CRC16=0xF006、RSSI -61 dBm、退避 2 s、输入约 566 token/输出约 286 token（示例单价折算 USD 0.000513） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -61 dBm，帧长 54 B，CRC16=0xF006 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-021 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D01-new-021）

- **误区 1：** 把「本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-021）。纠正：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI…（记录 D01-new-021）。
- **误区 2：** 未核对版本与来源就引用参数：JetBrains AI 文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D01-new-021）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D01-new-021）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖默认使用 JetBrains AI 服务或可配置本地/第三方模型…，必须保留失败输出与 diff（D01-new-021）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-021）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3046 示例：帧长 54 B、CRC16=0xF006、RSSI -61 dBm、退避 2 s、输入约 566 token/输出约 286 token（示例单价折算 USD 0.000513） 仅作口径说明，上板需仪器与环境记录（D01-new-021）。纠正：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能…（记录 D01-new-021）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-021）。纠正：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI…（记录 D01-new-021）。

## 验收检查清单（D01-new-021）

- [ ] 核验 JetBrains AI Assistant 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-021）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-021）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-021）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-021）
- [ ] 命令可复制复跑并记录退出码（D01-new-021）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-021）
- [ ] 已保存 `Alt+Enter 触发 AI Actions` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-021）
- [ ] 已核对 JetBrains AI 文档的适用版本/章节并标注来源（D01-new-021）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-021）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-021）

## 相关页面（D01-new-021）

- 配套深化页：[r05-deepen-021-tool-21-failure-postmortem-handoff.md](r05-deepen-021-tool-21-failure-postmortem-handoff.md)
- 同模块关联：[r05-004-tool-04-routing-context.md](r05-004-tool-04-routing-context.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与核验日期（D01-new-021）

以下来源用于「JetBrains AI Assistant 失败案例复盘核对表…」 口径核对（记录 D01-new-021），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- JetBrains AI 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-021）
- JetBrains AI 定价：[https://www.jetbrains.com/ai-ides/buy/](https://www.jetbrains.com/ai-ides/buy/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-021）
- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-021）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-021）

---

**上一篇**：[Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制](./r05-020-tool-20-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[JetBrains Junie 事实卡：弱网与并发压测（网络/协议调试边界）](./r05-022-tool-22-weaknet-stress.md)
