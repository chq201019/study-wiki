---
title: "Cline 失败案例复盘评估：从官方来源到无线项目验收"
description: "核验 Cline 在失败案例复盘上的事实与边界，并映射到无线 OTA 升级、签名与回滚调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Cline 文档 · https://docs.cline.bot/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Cline 仓库 · https://github.com/cline/cline · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Cline 失败案例复盘评估：从官方来源到无线项目验收

「Cline 失败案例复盘评估：从官方来源到无线项目验收」不假设读者已记住手册细节，因此把对象「Cline（无线 OTA 升级、签名与回滚场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-009）。本页按失败案例复盘组织：验收命令为 `VS Code 侧栏打开 Cline`，通过标准为「核验 Cline 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 1882 示例：帧长 90 B、CRC16=0x9F3A、RSSI -52 dBm、退避 4 s、输入约 802 token/输出约 562 token（示例单价折算 USD 0.000915）。

## 本页信息卡：Cline 失败案例复盘评估…（D01-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Cline（无线 OTA 升级、签名与回滚场景） · 记录 D01-new-009 |
| 主题焦点 | 核验 Cline 在失败案例复盘上的事实与边界，并映射到无线 OTA 升级、签名与回滚调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16） · 记录 D01-new-009 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D01-new-009 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D01-new-009 |
| 主验证命令 | `VS Code 侧栏打开 Cline` · 记录 D01-new-009 |
| 验收指标 | 核验 Cline 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-009 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D01-new-009 |

## 硬件/网络参数速查：Cline 失败案例复盘评估…（D01-new-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D01-new-009） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1882 示例：帧长 90 B、CRC16=0x9F3A、RSSI -52 dBm、退避 4 s、输入约 802 token/输出约 562 token（示例单价折算 USD 0.000915） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-009 的版本、链接与复查周期 |

## 可核验事实（10 条）（D01-new-009）

- **事实 1：** 工具身份：Cline 属于VS Code 编码代理扩展，厂商 Cline，适用版本 2026-12 当前稳定扩展版（D01-new-009）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；费用来自所选 provider API key（Anthropic/OpenAI/Gemini/OpenRouter/本地模型等），按每百万 token…（D01-new-009）
- **事实 3：** 许可事实：Apache-2.0 开源（cline/cline 仓为准）。（D01-new-009）
- **事实 4：** 数据条款：扩展本身不托管模型请求，数据发送到用户配置的 provider；训练/留存条款取决于 provider 与账户设置，企业需选零留存端点。（D01-new-009）
- **事实 5：** 上下文限制：上下文由 @file/@folder/@url 引用、工作区文件列表与 MCP 工具输出组成；受模型窗口与上下文管理策略限制。（D01-new-009）
- **事实 6：** 平台与模型：VS Code（含 VSCodium）扩展市场；支持任意 OpenAI 兼容、Anthropic、Gemini、Bedrock、Vertex、本地 Ollama/LM Studio…（D01-new-009）
- **事实 7：** 命令示例：`VS Code 侧栏打开 Cline；命令面板 Cline: New Task；自动批准在 Auto-approve 菜单勾选；配置存于 VS Code 设置与 .clinerules。`（D01-new-009）
- **事实 8：** 权限与沙箱：默认每一步读写与终端命令需批准；Auto-approve 可按读取/写入/执行/联网分项开启；计划/执行模式与 .clinerules 约束行为。（D01-new-009）
- **事实 9：** 补充能力与网络调试映射：支持 .clinerules 目录、MCP 服务器、工作流与 Plan/Act 模式；检查点可回滚文件修改。；本页角度失败案例复盘，场景无线 OTA 升级、签名与回滚（D01-new-009）
- **事实 10：** 官方来源：Cline 文档 https://docs.cline.bot/；核验日期 2026-12-16（D01-new-009）

## 工程边界与上下文：Cline 失败案例复盘评估…（D01-new-009）

面向无线 OTA 升级、签名与回滚的「Cline 失败案例复盘评估：从官方来源到无线项目验收」（D01-new-009）：先列失败案例复盘的输入/输出与判定阈值，再运行 `VS Code 侧栏打开 Cline` 对照结果。（记录 S1882-5017/1） 执行顺序采用单变量：先记录基线 `VS Code 侧栏打开 Cline`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S1882-5017/2）

现场记录要点：OTA 分区大小小于新镜像或分区表未更新；填写时附上 D01-new-009 与编号 S1882-5017。现场核对项（D01-new-009）：核验 Cline 官方价格/版本/许可/数据条款（2026-12-16），同时保留 S1882-5017 的原始输出。复核清单第 D01-new-009 项：只读/写操作权限分级并测试拒绝越界（编号 S1882-5017）。

另一条可核验信息：抓包/日志输出脱敏且不含 token 或密码；它决定无线 OTA 升级、签名与回滚的排错顺序与回退点（D01-new-009 / S1882-5017）。把上述事实落到无线 OTA 升级、签名与回滚场景：按最小权限配置规则/沙箱并测试越界，最终以 `VS Code 侧栏打开 Cline` 输出复核（D01-new-009 / S1882-5017）。本页 D01-new-009 的种子算例（S1882-5017）：帧长 90 B、CRC16=0x9F3A、RSSI -52 dBm、退避 4 s、输入约 802 token/输出约 562 token（USD 0.000915）（补充：见「Cline 失败案例复盘评估：从官方来源到无线项目验收」）。

关键参数包括 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，寄存器/协议字段涉及 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「Cline 失败案例复盘评估：从官方来源到无线项目验收」）。（记录 S1882-5017/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S1882-5017/4）

围绕 D01-new-009，工具身份：Cline 属于VS Code 编码代理扩展，厂商 Cline，适用版本 2026-12 当前稳定扩展版（D01-new-009）；该条对应记录编号 S1882-5017。从无线 OTA 升级、签名与回滚的观测点出发，许可事实：Apache-2.0 开源（cline/cline 仓为准）。（D01-new-009）；D01-new-009 的复跑结果记入 S1882-5017。记录 D01-new-009 的关键前提：上下文限制：上下文由 @file/@folder/@url 引用、工作区文件列表与 MCP 工具输出组成；受模型窗口与上下文管理策略限制。（D01-new-009）；对应 S1882-5017 的证据文件。本页 D01-new-009 的种子算例（S1882-5017）：帧长 90 B、CRC16=0x9F3A、RSSI -52 dBm、退避 4 s、输入约 802 token/输出约 562 token（USD 0.000915）（补充：见「Cline 失败案例复盘评估：从官方来源到无线项目验收」）。

本页 D01-new-009 的讨论边界限定在 Cline（无线 OTA 升级、签名与回滚场景）：不做无关 refactor，只围绕失败案例复盘收集可验证证据，种子 1882 示例：帧长 90 B、CRC16=0x9F3A、RSSI -52 dBm、退避 4 s、输入约 802 token/输出约 562 token（示例单价折算 USD 0.000915）。（记录 S1882-5017/5） 对 D01-new-009 的预算口径（S1882-5017）：输入 802 token、输出 562 token、折算 USD 0.000915；伴随 0x9F3A/90 B/-52 dBm/4 s 的复算参数。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类无线 OTA 升级、签名与回滚故障先读本页清单避免重复踩坑（补充：见「Cline 失败案例复盘评估：从官方来源到无线项目验收」）。（记录 S1882-5017/6）

具体到 D01-new-009：命令示例：`VS Code 侧栏打开 Cline；命令面板 Cline: New Task；自动批准在 Auto-approve 菜单勾选；配置存于 VS Code 设置与 .clinerules。`（D01-new-009）。结合失败案例复盘，补充能力与网络调试映射：支持 .clinerules 目录、MCP 服务器、工作流与 Plan/Act 模式；检查点可回滚文件修改。；本页角度失败案例复盘，场景无线 OTA 升级、签名与回滚（D01-new-009）；若与预期不符，按 S1882-5017 回到原始证据定位（D01-new-009）。记录 D01-new-009 的关键前提：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间；对应 S1882-5017 的证据文件。

## 方法要点（8 条）（D01-new-009）

1. **范围与完成定义。** 「Cline 失败案例复盘评估：从官方来源到无线项目验收」的第一约束是边界：对象 Cline（无线 OTA 升级、签名与回滚场景），方法失败案例复盘，禁止把示例值当实测，任何范围外优化另立任务。记录 D01-new-009：对象 Cline（无线 OTA 升级、签名与回滚场景），方法失败案例复盘，验收命令 `VS Code 侧栏打开 Cline`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-09-failure-postmortem，来源锚点 Cline 文档，算例/预算种子 1882 示例：帧长 90 B、CRC16=0x9F3A、RSSI -52 dBm、退避 4 s、输入约 802 token/输出约 562 token（示例单价折算 USD 0.000915）。
3. **事实参数与口径。** 引用官方来源 Cline 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D01-new-009：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D01-new-009：先执行 `VS Code 侧栏打开 Cline` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 Cline 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `VS Code 侧栏打开 Cline` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D01-new-009）：核验 Cline 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：默认每一步读写与终端命令需批准；Auto-approve 可按读取/写入/执行/联网分项开启；计划/执行模式与…；次级风险：扩展本身不托管模型请求，数据发送到用户配置的 provider；训练/留存条款取决于 provider 与账户设置…。两者都应写成反例/失败注入并加入回归集。反例记录（D01-new-009）：默认每一步读写与终端命令需批准；Auto-approve 可按读取/写入/执行/联网分项开启；计划/执行模式与…；次级风险扩展本身不托管模型请求，数据发送到用户配置的 provider；训练/留存条款取决于 provider 与账户设置…。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 1882 示例：帧长 90 B、CRC16=0x9F3A、RSSI -52 dBm、退避 4 s、输入约 802 token/输出约 562 token（示例单价折算 USD 0.000915） 记录。边界记录（D01-new-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D01-new-009）：下次重跑 `VS Code 侧栏打开 Cline`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D01-new-009）

以下命令按无线 OTA 升级、签名与回滚与失败案例复盘的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-009）（补充：见「Cline 失败案例复盘评估：从官方来源到无线项目验收」）。

```bash
VS Code 侧栏打开 Cline
命令面板 Cline: New Task
自动批准在 Auto-approve 菜单勾选
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
# 证据保存与校验：种子 1882 示例：帧长 90 B、CRC16=0x9F3A、RSSI -52 dBm、退避 4 s、输入约 802 token/输出约 562 token（示例单价折算 USD 0.000915）
sha256sum evidence_D01-new-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-009）

```json
{
  "tool": "Cline",
  "version": "2026-12 当前稳定扩展版",
  "aspect": "失败案例复盘",
  "price_reviewed_at": "2026-12-16",
  "permission": "默认每一步读写与终端命令需批准；Auto-approve 可按读取/写入/执行/联网分项开启；计划/执行模式与 .clinerules 约束行为。",
  "data_terms": "扩展本身不托管模型请求，数据发送到用户配置的 provider；训练/留存条款取决于 provider 与账户设置，企业需选零留存端点。",
  "limit": "上下文由 @file/@folder/@url 引用、工作区文件列表与 MCP 工具输出组成；受模型窗口与上下文管理策略限制。"
}
```

## 检查维度对照（D01-new-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Cline 失败案例复盘评估：从官方来源到无线项目验…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「Cline 失败案例复盘评估：从官方来源到无线项目验…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「Cline 失败案例复盘评估：从官方来源到无线项目验…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「Cline 失败案例复盘评估：从官方来源到无线项目验…」核对：核验 Cline 官方价格/版本/许可/数据条款… | 是否满足「核验 Cline 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `VS Code 侧栏打开 Cline` 输出/日志 | 通过 / 需复核（D01-new-009） |
| 检查维度 5 | 「Cline 失败案例复盘评估：从官方来源到无线项目验…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `VS Code 侧栏打开 Cline` 输出/日志 | 通过 / 需复核（D01-new-009） |

## 资源与成本口径（D01-new-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 802 token / 输出约 562 token | 按示例单价折算 USD 0.000915；种子 1882 示例：帧长 90 B、CRC16=0x9F3A、RSSI -52 dBm、退避 4 s、输入约 802 token/输出约 562 token（示例单价折算 USD 0.000915） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -52 dBm，帧长 90 B，CRC16=0x9F3A | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D01-new-009）

- **误区 1：** 把「默认每一步读写与终端命令需批准；Auto-approve 可按读取/写入/执行/联网分项开启；计划…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-009）。纠正：扩展本身不托管模型请求，数据发送到用户配置的 provider；训练/留存条款取决于 provider 与账户设置…（记录 D01-new-009）。
- **误区 2：** 未核对版本与来源就引用参数：Cline 文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D01-new-009）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D01-new-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖扩展本身不托管模型请求，数据发送到用户配置的 provider；训练…，必须保留失败输出与 diff（D01-new-009）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1882 示例：帧长 90 B、CRC16=0x9F3A、RSSI -52 dBm、退避 4 s、输入约 802 token/输出约 562 token（示例单价折算 USD 0.000915） 仅作口径说明，上板需仪器与环境记录（D01-new-009）。纠正：默认每一步读写与终端命令需批准；Auto-approve 可按读取/写入/执行/联网分项开启；计划/执行模式与…（记录 D01-new-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-009）。纠正：扩展本身不托管模型请求，数据发送到用户配置的 provider；训练/留存条款取决于 provider 与账户设置…（记录 D01-new-009）。

## 交付前自查（D01-new-009）

- [ ] 核验 Cline 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-009）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-009）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-009）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-009）
- [ ] 命令可复制复跑并记录退出码（D01-new-009）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-009）
- [ ] 已保存 `VS Code 侧栏打开 Cline` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-009）
- [ ] 已核对 Cline 文档的适用版本/章节并标注来源（D01-new-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-009）

## 相关条目（D01-new-009）

- 配套深化页：[r05-deepen-009-tool-09-failure-postmortem-handoff.md](r05-deepen-009-tool-09-failure-postmortem-handoff.md)
- 同模块关联：[r05-027-tool-27-mcp-perm.md](r05-027-tool-27-mcp-perm.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 引用来源与核验（D01-new-009）

以下来源用于「Cline 失败案例复盘评估：从官方来源到无线项目验收」 口径核对（记录 D01-new-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Cline 文档：[https://docs.cline.bot/](https://docs.cline.bot/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-009）
- Cline 仓库：[https://github.com/cline/cline](https://github.com/cline/cline)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-009）
- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-009）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-009）

---

**上一篇**：[Windsurf 事实卡：跨工具同任务对照（网络/协议调试边界）](./r05-008-tool-08-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向联网固件团队的 Roo Code 弱网与并发压测核对](./r05-010-tool-10-weaknet-stress.md)
