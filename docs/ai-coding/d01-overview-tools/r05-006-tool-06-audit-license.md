---
title: "GitHub Copilot CLI 事实卡：审计证据、合规与许可的价格、许可、权限与限制"
description: "核验 GitHub Copilot CLI 在审计证据、合规与许可上的事实与边界，并映射到 LwIP/TCP 协议栈与 Socket 排错调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Copilot CLI 文档 · https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Copilot 定价 · https://github.com/features/copilot/plans · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# GitHub Copilot CLI 事实卡：审计证据、合规与许可的价格、许可、权限与限制

「GitHub Copilot CLI 事实卡：审计证据、合规与许可的价格、许可、权限与限制」不假设读者已记住手册细节，因此把对象「GitHub Copilot CLI（LwIP/TCP 协议栈与 Socket 排错场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-006）。本页按审计证据、合规与许可组织：验收命令为 `copilot --version`，通过标准为「核验 GitHub Copilot CLI 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 1591 示例：帧长 39 B、CRC16=0x4B07、RSSI -91 dBm、退避 2 s、输入约 511 token/输出约 271 token（示例单价折算 USD 0.000478）。

## 本页信息卡：GitHub Copilot CLI…（D01-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot CLI（LwIP/TCP 协议栈与 Socket 排错场景） · 记录 D01-new-006 |
| 主题焦点 | 核验 GitHub Copilot CLI 在审计证据、合规与许可上的事实与边界，并映射到 LwIP/TCP 协议栈与 Socket 排错调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源… · 记录 D01-new-006 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D01-new-006 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D01-new-006 |
| 主验证命令 | `copilot --version` · 记录 D01-new-006 |
| 验收指标 | 核验 GitHub Copilot CLI 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-006 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D01-new-006 |

## 参数、时序与日志速查：GitHub Copilot CLI 事实卡…（D01-new-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D01-new-006） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1591 示例：帧长 39 B、CRC16=0x4B07、RSSI -91 dBm、退避 2 s、输入约 511 token/输出约 271 token（示例单价折算 USD 0.000478） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-006 的版本、链接与复查周期 |

## 具体事实（10 项）（D01-new-006）

- **事实 1：** 工具身份：GitHub Copilot CLI 属于终端编码代理，厂商 GitHub，适用版本 2026-12 当前公开版（D01-new-006）
- **事实 2：** 计费事实：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量；超额与额外模型使用按官网说明计费。（D01-new-006）
- **事实 3：** 许可事实：专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发。（D01-new-006）
- **事实 4：** 数据条款：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。（D01-new-006）
- **事实 5：** 上下文限制：上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用，具体窗口随所选模型变化。（D01-new-006）
- **事实 6：** 平台与模型：macOS、Linux、Windows；需要 GitHub 账户或令牌认证，可接入 MCP 工具。（D01-new-006）
- **事实 7：** 命令示例：`copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；/login 登录。`（D01-new-006）
- **事实 8：** 权限与沙箱：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool、--deny-tool 控制。（D01-new-006）
- **事实 9：** 补充能力与网络调试映射：支持 AGENTS.md/自定义指令、MCP 服务器与 --allow-tool 'shell(git:*)' 细粒度授权；CLI 与 IDE Copilot 共享账户策略。；本页角度审计证据、合规与许可，场景 LwIP/TCP 协议栈与 Socket 排错（D01-new-006）
- **事实 10：** 官方来源：Copilot CLI 文档 https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli；核验日期 2026-12-16（D01-new-006）

## 场景拆解与工程边界：GitHub Copilot CLI…（D01-new-006）

阅读「GitHub Copilot CLI 事实卡：审计证据、合规与许可的价格、许可、权限与限制」（D01-new-006）前先确认 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，再按审计证据、合规与许可收集证据并运行 `copilot --version`（补充：见「GitHub Copilot CLI 事实卡：审计证据、合规与许可的价格、许可、权限与限制」）。（记录 S1591-5583/1） 关键参数包括 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，寄存器/协议字段涉及 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S1591-5583/2）

围绕 D01-new-006，IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B；该条对应记录编号 S1591-5583。在 D01-new-006 的核查（编号 S1591-5583）中，握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms。把以下内容写入 D01-new-006 的复现记录：典型故障现象：connect 返回 -1 errno=11/ECONNREFUSED（S1591-5583）。

结合 LwIP/TCP 协议栈与 Socket 排错的现场条件，典型故障现象：recv 长期返回 0 或 EAGAIN；在 D01-new-006 中以 `copilot --version` 复验并登记 S1591-5583。另一条可核验信息：日志样例：E (14200) tcp: esp_transport_read: sock=54 select timeout=1000；它决定 LwIP/TCP 协议栈与 Socket 排错的排错顺序与回退点（D01-new-006 / S1591-5583）。示例值核对行（D01-new-006 / S1591-5583）：39 B、CRC16=0x4B07、-91 dBm、退避 2 s、token 511/271、费用 USD 0.000478。

关键参数包括 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，寄存器/协议字段涉及 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「GitHub Copilot CLI 事实卡：审计证据、合规与许可的价格、许可、权限与限制」）。（记录 S1591-5583/3） 本页算例/预算口径：种子 1591 示例：帧长 39 B、CRC16=0x4B07、RSSI -91 dBm、退避 2 s、输入约 511 token/输出约 271 token（示例单价折算 USD 0.000478）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S1591-5583/4）

工作底稿里应保留这一条：日志样例：E (16200) lwip: mem_malloc: could not allocate pbuf（D01-new-006 / S1591-5583）（补充：见「GitHub Copilot CLI 事实卡：审计证据、合规与许可的价格、许可、权限与限制」）。从风险控制角度，遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关；在 D01-new-006 中把它写成失败注入或回归用例（S1591-5583）。本页证据要求写明：把工具默认权限当最小授权，未审查外发与记录，并据此记录 S1591-5583。本页 S1591-5583 复算样例：0x4B07（CRC16）、39 B 载荷、-91 dBm、2 s、511/271 token、USD 0.000478，记录于 D01-new-006。

阅读「GitHub Copilot CLI 事实卡：审计证据、合规与许可的价格、许可、权限与限制」（D01-new-006）前先确认 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，再按审计证据、合规与许可收集证据并运行 `copilot --version`（补充：见「GitHub Copilot CLI 事实卡：审计证据、合规与许可的价格、许可、权限与限制」）。（记录 S1591-5583/5） 记录 D01-new-006/S1591-5583 的示例参数：39 B 帧、0x4B07 校验、-91 dBm、2 s 退避、511/271 token（USD 0.000478）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「GitHub Copilot CLI 事实卡：审计证据、合规与许可的价格、许可、权限与限制」）。（记录 S1591-5583/6）

在 D01-new-006 的证据表中补一行：规则文件/配置与当前版本字段一致（编号 S1591-5583）。从风险控制角度，抓包/日志输出脱敏且不含 token 或密码；在 D01-new-006 中把它写成失败注入或回归用例（S1591-5583）。检查 D01-new-006 时不要漏掉：按最小权限配置规则/沙箱并测试越界；把它对应到编号 S1591-5583 的命令输出。

## 落地步骤要点（8 条）（D01-new-006）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `copilot --version` 的退出码/摘要，再决定是否修改配置或代码。记录 D01-new-006：对象 GitHub Copilot CLI（LwIP/TCP 协议栈与 Socket 排错场景），方法审计证据、合规与许可，验收命令 `copilot --version`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-06-audit-license，来源锚点 Copilot CLI 文档，算例/预算种子 1591 示例：帧长 39 B、CRC16=0x4B07、RSSI -91 dBm、退避 2 s、输入约 511 token/输出约 271 token（示例单价折算 USD 0.000478）。
3. **事实参数与口径。** 引用官方来源 Copilot CLI 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D01-new-006：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D01-new-006：先执行 `copilot --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 GitHub Copilot CLI 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `copilot --version` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D01-new-006）：核验 GitHub Copilot CLI 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D01-new-006）：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用…；次级风险遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 1591 示例：帧长 39 B、CRC16=0x4B07、RSSI -91 dBm、退避 2 s、输入约 511 token/输出约 271 token（示例单价折算 USD 0.000478） 记录。边界记录（D01-new-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D01-new-006）：下次重跑 `copilot --version`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D01-new-006）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与审计证据、合规与许可的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-006）（补充：见「GitHub Copilot CLI 事实卡：审计证据、合规与许可的价格、许可、权限与限制」）。

```bash
copilot --version
copilot -p "修复 lint"
/model 切换模型
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
# 证据保存与校验：种子 1591 示例：帧长 39 B、CRC16=0x4B07、RSSI -91 dBm、退避 2 s、输入约 511 token/输出约 271 token（示例单价折算 USD 0.000478）
sha256sum evidence_D01-new-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-006）

```json
{
  "tool": "GitHub Copilot CLI",
  "version": "2026-12 当前公开版",
  "aspect": "审计证据、合规与许可",
  "price_reviewed_at": "2026-12-16",
  "permission": "默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool…",
  "data_terms": "遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。",
  "limit": "上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用，具体窗口随所选模型变化。"
}
```

## 核对、判定与证据矩阵（D01-new-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「GitHub Copilot CLI 事实卡…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「GitHub Copilot CLI 事实卡…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「GitHub Copilot CLI 事实卡…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「GitHub Copilot CLI 事实卡…」核对：核验 GitHub Copilot CLI 官方价格/版本/许可… | 是否满足「核验 GitHub Copilot CLI 官方价格/版本/许可/数据条款…」 | 命令 `copilot --version` 输出/日志 | 通过 / 需复核（D01-new-006） |
| 检查维度 5 | 「GitHub Copilot CLI 事实卡…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `copilot --version` 输出/日志 | 通过 / 需复核（D01-new-006） |

## 预算、重试与时间口径（D01-new-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 511 token / 输出约 271 token | 按示例单价折算 USD 0.000478；种子 1591 示例：帧长 39 B、CRC16=0x4B07、RSSI -91 dBm、退避 2 s、输入约 511 token/输出约 271 token（示例单价折算 USD 0.000478） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -91 dBm，帧长 39 B，CRC16=0x4B07 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D01-new-006）

- **误区 1：** 把「默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险）…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-006）。纠正：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。（记录 D01-new-006）。
- **误区 2：** 未核对版本与来源就引用参数：Copilot CLI 文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D01-new-006）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D01-new-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI…，必须保留失败输出与 diff（D01-new-006）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1591 示例：帧长 39 B、CRC16=0x4B07、RSSI -91 dBm、退避 2 s、输入约 511 token/输出约 271 token（示例单价折算 USD 0.000478） 仅作口径说明，上板需仪器与环境记录（D01-new-006）。纠正：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用…（记录 D01-new-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-006）。纠正：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。（记录 D01-new-006）。

## 签字前检查（D01-new-006）

- [ ] 核验 GitHub Copilot CLI 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-006）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-006）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-006）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-006）
- [ ] 命令可复制复跑并记录退出码（D01-new-006）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-006）
- [ ] 已保存 `copilot --version` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-006）
- [ ] 已核对 Copilot CLI 文档的适用版本/章节并标注来源（D01-new-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-006）

## 参考与互链（D01-new-006）

- 配套深化页：[r05-deepen-006-tool-06-audit-license-failure-postmortem.md](r05-deepen-006-tool-06-audit-license-failure-postmortem.md)
- 同模块关联：[r05-018-tool-18-audit-license.md](r05-018-tool-18-audit-license.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与口径核对（D01-new-006）

以下来源用于「GitHub Copilot CLI 事实卡：审计证据…」 口径核对（记录 D01-new-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Copilot CLI 文档：[https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-006）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-006）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-006）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-006）

---

**上一篇**：[GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁](./r05-005-tool-05-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Cursor 版本升级回归核对表：版本、命令与数据边界](./r05-007-tool-07-upgrade-regression.md)
