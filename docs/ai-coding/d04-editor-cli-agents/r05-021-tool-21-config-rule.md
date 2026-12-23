---
title: "JetBrains AI Assistant 配置与规则文件：LwIP/TCP 协议栈与 Socket 排错项目落地"
description: "围绕 JetBrains AI Assistant 的配置与规则文件：AGENTS.md/CLAUDE.md/.cursorrules/opencode.json 等规则文件中的网络调试约束、命令白名单与项目上下文，结合 LwIP/TCP 协议栈与…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "JetBrains AI 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "JetBrains AI 定价 · https://www.jetbrains.com/ai-ides/buy/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# JetBrains AI Assistant 配置与规则文件：LwIP/TCP 协议栈与 Socket 排错项目落地

「JetBrains AI Assistant 配置与规则文件：LwIP/TCP 协议栈与 Socket 排错项目落地」不假设读者已记住手册细节，因此把对象「JetBrains AI Assistant（LwIP/TCP 协议栈与 Socket 排错场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-021）。本页按配置与规则文件组织：验收命令为 `Alt+Enter 触发 AI Actions`，通过标准为「核验 JetBrains AI Assistant 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 6073 示例：帧长 81 B、CRC16=0xD7E9、RSSI -63 dBm、退避 8 s、输入约 793 token/输出约 433 token（示例单价折算 USD 0.000757）。

## 场景事实卡：JetBrains AI Assista…（D04-new-021）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | JetBrains AI Assistant（LwIP/TCP 协议栈与 Socket 排错场景） · 记录 D04-new-021 |
| 主题焦点 | 围绕 JetBrains AI Assistant 的配置与规则文件：AGENTS.md/CLAUDE.md/.cursorrules/opencode.json 等规则文件中的网络调试约束、命令白名单与项目上下文… · 记录 D04-new-021 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D04-new-021 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D04-new-021 |
| 主验证命令 | `Alt+Enter 触发 AI Actions` · 记录 D04-new-021 |
| 验收指标 | 核验 JetBrains AI Assistant 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-021 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D04-new-021 |

## 故障现象与参数对照：JetBrains AI Assistant…（D04-new-021）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D04-new-021） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6073 示例：帧长 81 B、CRC16=0xD7E9、RSSI -63 dBm、退避 8 s、输入约 793 token/输出约 433 token（示例单价折算 USD 0.000757） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-021 的版本、链接与复查周期 |

## 具体事实（10 项）（D04-new-021）

- **事实 1：** 工具身份：JetBrains AI Assistant 属于IDE 内置 AI 助手，厂商 JetBrains，适用版本 2026-12 当前版本（D04-new-021）
- **事实 2：** 计费事实：随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额/credits 计，超出按官网说明。（D04-new-021）
- **事实 3：** 许可事实：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发。（D04-new-021）
- **事实 4：** 数据条款：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款，企业可禁用云端功能。（D04-new-021）
- **事实 5：** 上下文限制：上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化。（D04-new-021）
- **事实 6：** 平台与模型：IntelliJ IDEA、PyCharm、CLion、GoLand、WebStorm、Rider 等全系 IDE；支持本地模型与 OpenAI 兼容端点。（D04-new-021）
- **事实 7：** 命令示例：`Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键 Alt+0；右键 Code With AI；设置中配置 Providers & Models。`（D04-new-021）
- **事实 8：** 权限与沙箱：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能、限制第三方模型与代理设置。（D04-new-021）
- **事实 9：** 补充能力与网络调试映射：支持 AI Chat、Code Completion、Explain/Refactor、Commit message 生成与 Junie 代理；可挂接 MCP 服务器。；本页角度配置与规则文件，场景 LwIP/TCP 协议栈与 Socket 排错（D04-new-021）
- **事实 10：** 官方来源：JetBrains AI 文档 https://www.jetbrains.com/help/ai-assistant/；核验日期 2026-12-16（D04-new-021）

## 适用场景与风险边界：JetBrains AI Assista…（D04-new-021）

「JetBrains AI Assistant 配置与规则文件：LwIP/TCP 协议栈与 Socket…」是 D04-new-021 的核心记录：对象 JetBrains AI Assistant（LwIP/TCP 协议栈与 Socket 排错场景），方法配置与规则文件，所有数值均标注来源/测试条件，种子 6073 示例：帧长 81 B、CRC16=0xD7E9、RSSI -63 dBm、退避 8 s、输入约 793 token/输出约 433 token（示例单价折算 USD 0.000757）。（记录 S6073-7503/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 JetBrains AI 文档的版本与访问日期。（记录 S6073-7503/2）

在 D04-new-021 的核查（编号 S6073-7503）中，核对官方文档、版本与价格/许可字段。围绕 D04-new-021，用网络调试任务验证命令与输出；该条对应记录编号 S6073-7503。在 D04-new-021 的证据表中补一行：计费事实：随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额/credits 计，超出按官网说明。（D04-new-021）（编号 S6073-7503）。

执行配置与规则文件时注意：许可事实：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发。（D04-new-021）；最终由 D04-new-021 的清单核验（S6073-7503）。针对配置与规则文件的落地：上下文限制：上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化。（D04-new-021）；把 D04-new-021 的判定结果写入 S6073-7503。编号 S6073-7503（D04-new-021）的算例条件：CRC16=0xD7E9，帧长 81 B，信号 -63 dBm，重试退避 8 s，预算 793+433 token（USD 0.000757）。

团队复用时把本页的检查清单和模板放入 LwIP/TCP 协议栈与 Socket 排错的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「JetBrains AI Assistant 配置与规则文件：LwIP/TCP 协议栈与 Socket 排错项目落地」）。（记录 S6073-7503/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S6073-7503/4）

把以下内容写入 D04-new-021 的复现记录：命令示例：`Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键 Alt+0；右键 Code With AI；设置中配置 Providers & Models。`（D04-new-021）（S6073-7503）。执行配置与规则文件时注意：补充能力与网络调试映射：支持 AI Chat、Code Completion、Explain/Refactor、Commit message 生成与 Junie 代理；可挂接 MCP 服务器。；本页角度配置与规则文件，场景 LwIP/TCP 协议栈与 Socket 排错（D04-new-021）；最终由 D04-new-021 的清单核验（S6073-7503）。复核 D04-new-021 时逐字确认：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B（S6073-7503）。本页 S6073-7503 复算样例：0xD7E9（CRC16）、81 B 载荷、-63 dBm、8 s、793/433 token、USD 0.000757，记录于 D04-new-021。

页面 D04-new-021 以 JetBrains AI Assistant（LwIP/TCP 协议栈与 Socket 排错场景） 为中心，不做范围外改动；主线配置与规则文件，种子 6073 示例：帧长 81 B、CRC16=0xD7E9、RSSI -63 dBm、退避 8 s、输入约 793 token/输出约 433 token（示例单价折算 USD 0.000757）。（记录 S6073-7503/5） 本页 D04-new-021 的种子算例（S6073-7503）：帧长 81 B、CRC16=0xD7E9、RSSI -63 dBm、退避 8 s、输入约 793 token/输出约 433 token（USD 0.000757）。验收以「核验 JetBrains AI Assistant 官方价格/版本/许可/数据条款（2026-12-16）」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「JetBrains AI Assistant 配置与规则文件：LwIP/TCP 协议栈与 Socket 排错项目落地」）。（记录 S6073-7503/6）

对 D04-new-021 而言，握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms，这是后续判定与回归的依据（S6073-7503）。在执行记录中补充：典型故障现象：connect 返回 -1 errno=11/ECONNREFUSED，并由 D04-new-021 的验收清单核对（S6073-7503）。对 D04-new-021 而言，典型故障现象：大包发送卡住/半包解析错，这是后续判定与回归的依据（S6073-7503）。

## 实践要点速览（8 条）（D04-new-021）

1. **范围与完成定义。** 处理「JetBrains AI Assistant 配置与规则文件：LwIP/TCP 协议栈与 Socket…」时先固定完成定义：以 `Alt+Enter 触发 AI Actions` 复跑并满足「核验 JetBrains AI Assistant 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 JetBrains AI Assistant（LwIP/TCP 协议栈与 Socket 排错场景），不顺手修改无关模块。记录 D04-new-021：对象 JetBrains AI Assistant（LwIP/TCP 协议栈与 Socket 排错场景），方法配置与规则文件，验收命令 `Alt+Enter 触发 AI Actions`。
2. **输入证据与上下文。** 把 JetBrains AI 文档的适用版本、章节与本地 `Alt+Enter 触发 AI Actions` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-21-config-rule，来源锚点 JetBrains AI 文档，算例/预算种子 6073 示例：帧长 81 B、CRC16=0xD7E9、RSSI -63 dBm、退避 8 s、输入约 793 token/输出约 433 token（示例单价折算 USD 0.000757）。
3. **事实参数与口径。** 引用官方来源 JetBrains AI 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D04-new-021：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D04-new-021：先执行 `Alt+Enter 触发 AI Actions` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D04-new-021）：核验 JetBrains AI Assistant 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D04-new-021）：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能…；次级风险默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains…。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 6073 示例：帧长 81 B、CRC16=0xD7E9、RSSI -63 dBm、退避 8 s、输入约 793 token/输出约 433 token（示例单价折算 USD 0.000757） 记录。边界记录（D04-new-021）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D04-new-021）：下次重跑 `Alt+Enter 触发 AI Actions`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D04-new-021）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与配置与规则文件的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-021）。

```bash
Alt+Enter 触发 AI Actions
AI Assistant 工具窗快捷键 Alt+0
右键 Code With AI
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
# 证据保存与校验：种子 6073 示例：帧长 81 B、CRC16=0xD7E9、RSSI -63 dBm、退避 8 s、输入约 793 token/输出约 433 token（示例单价折算 USD 0.000757）
sha256sum evidence_D04-new-021.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-021）

```json
{
  "tool": "JetBrains AI Assistant",
  "version": "2026-12 当前版本",
  "aspect": "配置与规则文件",
  "price_reviewed_at": "2026-12-16",
  "permission": "本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能、限制第三方模型与代理设置。",
  "data_terms": "默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款，企业可禁用云端功能。",
  "limit": "上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化。"
}
```

## 检查维度对照（D04-new-021）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「JetBrains AI Assistant…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「JetBrains AI Assistant…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「JetBrains AI Assistant…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「JetBrains AI Assistant…」核对：核验 JetBrains AI Assistant 官方价格/版本… | 是否满足「核验 JetBrains AI Assistant 官方价格/版本/许可/数据条款…」 | 命令 `Alt+Enter 触发 AI Actions` 输出/日志 | 通过 / 需复核（D04-new-021） |
| 检查维度 5 | 「JetBrains AI Assistant…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `Alt+Enter 触发 AI Actions` 输出/日志 | 通过 / 需复核（D04-new-021） |

## token/重试预算表（D04-new-021）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 793 token / 输出约 433 token | 按示例单价折算 USD 0.000757；种子 6073 示例：帧长 81 B、CRC16=0xD7E9、RSSI -63 dBm、退避 8 s、输入约 793 token/输出约 433 token（示例单价折算 USD 0.000757） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -63 dBm，帧长 81 B，CRC16=0xD7E9 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-021 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D04-new-021）

- **误区 1：** 把「本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-021）。纠正：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI…（记录 D04-new-021）。
- **误区 2：** 未核对版本与来源就引用参数：JetBrains AI 文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D04-new-021）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D04-new-021）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖默认使用 JetBrains AI 服务或可配置本地/第三方模型…，必须保留失败输出与 diff（D04-new-021）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-021）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6073 示例：帧长 81 B、CRC16=0xD7E9、RSSI -63 dBm、退避 8 s、输入约 793 token/输出约 433 token（示例单价折算 USD 0.000757） 仅作口径说明，上板需仪器与环境记录（D04-new-021）。纠正：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能…（记录 D04-new-021）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-021）。纠正：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI…（记录 D04-new-021）。

## 验收核对表（D04-new-021）

- [ ] 核验 JetBrains AI Assistant 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-021）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-021）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-021）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-021）
- [ ] 命令可复制复跑并记录退出码（D04-new-021）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-021）
- [ ] 已保存 `Alt+Enter 触发 AI Actions` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-021）
- [ ] 已核对 JetBrains AI 文档的适用版本/章节并标注来源（D04-new-021）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-021）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-021）

## 关联阅读（D04-new-021）

- 配套深化页：[r05-deepen-021-tool-21-config-rule-audit-license.md](r05-deepen-021-tool-21-config-rule-audit-license.md)
- 同模块关联：[r05-011-tool-11-config-rule.md](r05-011-tool-11-config-rule.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 引用来源与核验（D04-new-021）

以下来源用于「JetBrains AI Assistant 配置与规则文件…」 口径核对（记录 D04-new-021），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- JetBrains AI 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-021）
- JetBrains AI 定价：[https://www.jetbrains.com/ai-ides/buy/](https://www.jetbrains.com/ai-ides/buy/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-021）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-021）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-021）

---

**上一篇**：[Replit Agent 团队策略、成本与退出迁移拆分与验收：CoAP/Thread案例](./r05-020-tool-20-team-cost-exit.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与网络沙箱手册：JetBrains Junie × 以太网 PHY/RJ45 链路与 R](./r05-022-tool-22-permission-sandbox.md)
