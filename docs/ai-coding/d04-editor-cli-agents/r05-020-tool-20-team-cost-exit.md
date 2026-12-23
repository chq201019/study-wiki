---
title: "Replit Agent 团队策略、成本与退出迁移拆分与验收：CoAP/Thread案例"
description: "围绕 Replit Agent 的团队策略、成本与退出迁移：团队使用代理的席位/配额/审计策略、成本计量与供应商迁移退出路径，结合 CoAP 与 Thread/Matter 入网调试给出命令、权限边界、失败回退与可复现验证（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Replit Agent 文档 · https://docs.replit.com/replitai/agent · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Replit 定价 · https://replit.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Replit Agent 团队策略、成本与退出迁移拆分与验收：CoAP/Thread案例

「Replit Agent 团队策略、成本与退出迁移拆分与验收：CoAP/Thread案例」不假设读者已记住手册细节，因此把对象「Replit Agent（CoAP 与 Thread/Matter 入网场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-020）。本页按团队策略、成本与退出迁移组织：验收命令为 `在 Replit 项目点击 Agent 按钮或用提示框描述需求`，通过标准为「核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 5976 示例：帧长 104 B、CRC16=0xBBD8、RSSI -76 dBm、退避 2 s、输入约 696 token/输出约 336 token（示例单价折算 USD 0.000612）。

## 对象、参数与验收锚点：Replit Agent 团队策略…（D04-new-020）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Replit Agent（CoAP 与 Thread/Matter 入网场景） · 记录 D04-new-020 |
| 主题焦点 | 围绕 Replit Agent 的团队策略、成本与退出迁移：团队使用代理的席位/配额/审计策略、成本计量与供应商迁移退出路径，结合 CoAP 与 Thread/Matter 入网调试给出命令、权限边界… · 记录 D04-new-020 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D04-new-020 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D04-new-020 |
| 主验证命令 | `在 Replit 项目点击 Agent 按钮或用提示框描述需求` · 记录 D04-new-020 |
| 验收指标 | 核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-020 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D04-new-020 |

## 硬件/网络参数速查：Replit Agent 团队策略…（D04-new-020）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D04-new-020） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5976 示例：帧长 104 B、CRC16=0xBBD8、RSSI -76 dBm、退避 2 s、输入约 696 token/输出约 336 token（示例单价折算 USD 0.000612） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-020 的版本、链接与复查周期 |

## 本页事实清单（D04-new-020）

- **事实 1：** 工具身份：Replit Agent 属于云端一体化开发代理，厂商 Replit，适用版本 2026-12 当前在线版（D04-new-020）
- **事实 2：** 计费事实：随 Replit 订阅提供：Starter 免费有限额度，Core 约 20 美元/月、Teams 按席位、Enterprise 定制；Agent 用量按 credits/checkpoint…（D04-new-020）
- **事实 3：** 许可事实：专有商业云服务（Replit 条款）。（D04-new-020）
- **事实 4：** 数据条款：项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。（D04-new-020）
- **事实 5：** 上下文限制：Agent 读取项目文件、数据库与运行日志；上下文受会话与模型窗口限制，长任务分段 checkpoint。（D04-new-020）
- **事实 6：** 平台与模型：浏览器 Web IDE 与移动端；内置 Postgres、对象存储、部署与域名；模型由 Replit 托管并自动路由。（D04-new-020）
- **事实 7：** 命令示例：`在 Replit 项目点击 Agent 按钮或用提示框描述需求；Agent 自动创建文件并运行；通过 Shell 面板执行命令。`（D04-new-020）
- **事实 8：** 权限与沙箱：Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认，建议在分支/副本中试验。（D04-new-020）
- **事实 9：** 补充能力与网络调试映射：适合快速原型、Web 应用与教学；Checkpoint 可回滚到历史版本，团队版提供协作与权限管理。；本页角度团队策略、成本与退出迁移，场景 CoAP 与 Thread/Matter 入网（D04-new-020）
- **事实 10：** 官方来源：Replit Agent 文档 https://docs.replit.com/replitai/agent；核验日期 2026-12-16（D04-new-020）

## 场景拆解与工程边界：Replit Agent 团队策略…（D04-new-020）

D04-new-020 记录的对象为 Replit Agent（CoAP 与 Thread/Matter 入网场景），主验证命令 `在 Replit 项目点击 Agent 按钮或用提示框描述需求`；本文用团队策略、成本与退出迁移组织事实、操作与反例，种子 5976 示例：帧长 104 B、CRC16=0xBBD8、RSSI -76 dBm、退避 2 s、输入约 696 token/输出约 336 token（示例单价折算 USD 0.000612）。（记录 S5976-0572/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S5976-0572/2）

将核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16） 列为 D04-new-020 的必填证据（编号 S5976-0572）。围绕 D04-new-020，只读/写操作权限分级并测试拒绝越界；该条对应记录编号 S5976-0572。围绕 D04-new-020，核对官方文档、版本与价格/许可字段；该条对应记录编号 S5976-0572。

从 CoAP 与 Thread/Matter 入网的观测点出发，按最小权限配置规则/沙箱并测试越界；D04-new-020 的复跑结果记入 S5976-0572。执行团队策略、成本与退出迁移时注意：工具身份：Replit Agent 属于云端一体化开发代理，厂商 Replit，适用版本 2026-12 当前在线版（D04-new-020）；最终由 D04-new-020 的清单核验（S5976-0572）。示例值核对行（D04-new-020 / S5976-0572）：104 B、CRC16=0xBBD8、-76 dBm、退避 2 s、token 696/336、费用 USD 0.000612。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「Replit Agent 团队策略、成本与退出迁移拆分与验收：CoAP/Thread案例」）。（记录 S5976-0572/3） 最终交付包含：证据包、命令记录、种子 5976 示例：帧长 104 B、CRC16=0xBBD8、RSSI -76 dBm、退避 2 s、输入约 696 token/输出约 336 token（示例单价折算 USD 0.000612） 的预算说明、风险清单与验收签字。（记录 S5976-0572/4）

记录 D04-new-020 的关键前提：许可事实：专有商业云服务（Replit 条款）。（D04-new-020）；对应 S5976-0572 的证据文件。把上述事实落到 CoAP 与 Thread/Matter 入网场景：上下文限制：Agent 读取项目文件、数据库与运行日志；上下文受会话与模型窗口限制，长任务分段 checkpoint。（D04-new-020），最终以 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 输出复核（D04-new-020 / S5976-0572）。对 D04-new-020 而言，命令示例：`在 Replit 项目点击 Agent 按钮或用提示框描述需求；Agent 自动创建文件并运行；通过 Shell 面板执行命令。`（D04-new-020），这是后续判定与回归的依据（S5976-0572）。对 D04-new-020 的预算口径（S5976-0572）：输入 696 token、输出 336 token、折算 USD 0.000612；伴随 0xBBD8/104 B/-76 dBm/2 s 的复算参数。

本页 D04-new-020 的讨论边界限定在 Replit Agent（CoAP 与 Thread/Matter 入网场景）：不做无关 refactor，只围绕团队策略、成本与退出迁移收集可验证证据，种子 5976 示例：帧长 104 B、CRC16=0xBBD8、RSSI -76 dBm、退避 2 s、输入约 696 token/输出约 336 token（示例单价折算 USD 0.000612）。（记录 S5976-0572/5） 记录 D04-new-020/S5976-0572 的示例参数：104 B 帧、0xBBD8 校验、-76 dBm、2 s 退避、696/336 token（USD 0.000612）。本页算例/预算口径：种子 5976 示例：帧长 104 B、CRC16=0xBBD8、RSSI -76 dBm、退避 2 s、输入约 696 token/输出约 336 token（示例单价折算 USD 0.000612）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S5976-0572/6）

复核 D04-new-020 时逐字确认：补充能力与网络调试映射：适合快速原型、Web 应用与教学；Checkpoint 可回滚到历史版本，团队版提供协作与权限管理。；本页角度团队策略、成本与退出迁移，场景 CoAP 与 Thread/Matter 入网（D04-new-020）（S5976-0572）。把上述事实落到 CoAP 与 Thread/Matter 入网场景：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留，最终以 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 输出复核（D04-new-020 / S5976-0572）（补充：见「Replit Agent 团队策略、成本与退出迁移拆分与验收：CoAP/Thread案例」）。复核清单第 D04-new-020 项：CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz（编号 S5976-0572）。

## 操作要点（8 条）（D04-new-020）

1. **范围与完成定义。** 处理「Replit Agent 团队策略、成本与退出迁移拆分与验收：CoAP/Thread案例」时先固定完成定义：以 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 复跑并满足「核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 Replit Agent（CoAP 与 Thread/Matter 入网场景），不顺手修改无关模块。记录 D04-new-020：对象 Replit Agent（CoAP 与 Thread/Matter 入网场景），方法团队策略、成本与退出迁移，验收命令 `在 Replit 项目点击 Agent 按钮或用提示框描述需求`。
2. **输入证据与上下文。** 把 Replit Agent 文档的适用版本、章节与本地 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-20-team-cost-exit，来源锚点 Replit Agent 文档，算例/预算种子 5976 示例：帧长 104 B、CRC16=0xBBD8、RSSI -76 dBm、退避 2 s、输入约 696 token/输出约 336 token（示例单价折算 USD 0.000612）。
3. **事实参数与口径。** 引用官方来源 Replit Agent 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D04-new-020：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D04-new-020：先执行 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D04-new-020）：核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D04-new-020）：Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认，建议在分支…；次级风险项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D04-new-020）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D04-new-020）：下次重跑 `在 Replit 项目点击 Agent 按钮或用提示框描述需求`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D04-new-020）

以下命令按 CoAP 与 Thread/Matter 入网与团队策略、成本与退出迁移的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-020）。

```bash
在 Replit 项目点击 Agent 按钮或用提示框描述需求
Agent 自动创建文件并运行
通过 Shell 面板执行命令。
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
# 证据保存与校验：种子 5976 示例：帧长 104 B、CRC16=0xBBD8、RSSI -76 dBm、退避 2 s、输入约 696 token/输出约 336 token（示例单价折算 USD 0.000612）
sha256sum evidence_D04-new-020.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-020）

```json
{
  "tool": "Replit Agent",
  "version": "2026-12 当前在线版",
  "aspect": "团队策略、成本与退出迁移",
  "price_reviewed_at": "2026-12-16",
  "permission": "Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认，建议在分支/副本中试验。",
  "data_terms": "项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。",
  "limit": "Agent 读取项目文件、数据库与运行日志；上下文受会话与模型窗口限制，长任务分段 checkpoint。"
}
```

## 判定矩阵与证据（D04-new-020）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Replit Agent 团队策略…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「Replit Agent 团队策略…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「Replit Agent 团队策略…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「Replit Agent 团队策略…」核对：核验 Replit Agent 官方价格/版本/许可/数据条款… | 是否满足「核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 输出/日志 | 通过 / 需复核（D04-new-020） |
| 检查维度 5 | 「Replit Agent 团队策略…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 输出/日志 | 通过 / 需复核（D04-new-020） |

## 预算、重试与时间口径（D04-new-020）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 696 token / 输出约 336 token | 按示例单价折算 USD 0.000612；种子 5976 示例：帧长 104 B、CRC16=0xBBD8、RSSI -76 dBm、退避 2 s、输入约 696 token/输出约 336 token（示例单价折算 USD 0.000612） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -76 dBm，帧长 104 B，CRC16=0xBBD8 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-020 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D04-new-020）

- **误区 1：** 把「Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-020）。纠正：项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。（记录 D04-new-020）。
- **误区 2：** 未核对版本与来源就引用参数：Replit Agent 文档的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D04-new-020）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D04-new-020）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设…，必须保留失败输出与 diff（D04-new-020）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-020）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5976 示例：帧长 104 B、CRC16=0xBBD8、RSSI -76 dBm、退避 2 s、输入约 696 token/输出约 336 token（示例单价折算 USD 0.000612） 仅作口径说明，上板需仪器与环境记录（D04-new-020）。纠正：Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认，建议在分支…（记录 D04-new-020）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-020）。纠正：项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。（记录 D04-new-020）。

## 签字前检查（D04-new-020）

- [ ] 核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-020）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-020）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-020）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-020）
- [ ] 命令可复制复跑并记录退出码（D04-new-020）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-020）
- [ ] 已保存 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-020）
- [ ] 已核对 Replit Agent 文档的适用版本/章节并标注来源（D04-new-020）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-020）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-020）

## 参考与互链（D04-new-020）

- 配套深化页：[r05-deepen-020-tool-20-team-cost-exit-team-seat.md](r05-deepen-020-tool-20-team-cost-exit-team-seat.md)
- 同模块关联：[r05-008-tool-08-noninteractive-multifile.md](r05-008-tool-08-noninteractive-multifile.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 来源与口径核对（D04-new-020）

以下来源用于「Replit Agent 团队策略、成本与退出迁移拆分与验收…」 口径核对（记录 D04-new-020），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Replit Agent 文档：[https://docs.replit.com/replitai/agent](https://docs.replit.com/replitai/agent)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-020）
- Replit 定价：[https://replit.com/pricing](https://replit.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-020）
- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-020）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-020）

---

**上一篇**：[在BLE GATT/GAP 连接与通知调试中核验 Devin 的Hooks 门禁与失败阻断](./r05-019-tool-19-hooks-gates.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[JetBrains AI Assistant 配置与规则文件：LwIP/TCP 协议栈与 Soc](./r05-021-tool-21-config-rule.md)
