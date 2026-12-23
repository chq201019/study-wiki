---
title: "OpenHands 选型速查：审计证据、合规与许可与协议调试工作流"
description: "核验 OpenHands 在审计证据、合规与许可上的事实与边界，并映射到 LwIP/TCP 协议栈与 Socket 排错调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OpenHands 选型速查：审计证据、合规与许可与协议调试工作流

「OpenHands 选型速查：审计证据、合规与许可与协议调试工作流」不假设读者已记住手册细节，因此把对象「OpenHands（LwIP/TCP 协议栈与 Socket 排错场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-018）。本页按审计证据、合规与许可组织：验收命令为 `docker run 启动 OpenHands 镜像`，通过标准为「核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 2755 示例：帧长 123 B、CRC16=0x9BD3、RSSI -45 dBm、退避 1 s、输入约 1675 token/输出约 475 token（示例单价折算 USD 0.001073）。

## 对象、参数与验收锚点：OpenHands 选型速查：审计证据…（D01-new-018）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenHands（LwIP/TCP 协议栈与 Socket 排错场景） · 记录 D01-new-018 |
| 主题焦点 | 核验 OpenHands 在审计证据、合规与许可上的事实与边界，并映射到 LwIP/TCP 协议栈与 Socket 排错调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期… · 记录 D01-new-018 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D01-new-018 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D01-new-018 |
| 主验证命令 | `docker run 启动 OpenHands 镜像` · 记录 D01-new-018 |
| 验收指标 | 核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-018 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D01-new-018 |

## 协议参数与错误码速查：OpenHands 选型速查：审计证据…（D01-new-018）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D01-new-018） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2755 示例：帧长 123 B、CRC16=0x9BD3、RSSI -45 dBm、退避 1 s、输入约 1675 token/输出约 475 token（示例单价折算 USD 0.001073） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-018 的版本、链接与复查周期 |

## 具体事实（10 项）（D01-new-018）

- **事实 1：** 工具身份：OpenHands 属于开源自主编码代理平台，厂商 All Hands AI，适用版本 2026-12 当前稳定版（D01-new-018）
- **事实 2：** 计费事实：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本。（D01-new-018）
- **事实 3：** 许可事实：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能。（D01-new-018）
- **事实 4：** 数据条款：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。（D01-new-018）
- **事实 5：** 上下文限制：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建，长任务可压缩。（D01-new-018）
- **事实 6：** 平台与模型：Linux/macOS（Docker）；Web UI 与 CLI；支持任意 LiteLLM 兼容模型（OpenAI/Anthropic/本地等）。（D01-new-018）
- **事实 7：** 命令示例：`docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与 sandbox 设置。`（D01-new-018）
- **事实 8：** 权限与沙箱：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录。（D01-new-018）
- **事实 9：** 补充能力与网络调试映射：支持多代理协作、GitHub/GitLab 集成、微代理与评测框架；适合需要完整可审计事件流的自托管场景。；本页角度审计证据、合规与许可，场景 LwIP/TCP 协议栈与 Socket 排错（D01-new-018）
- **事实 10：** 官方来源：OpenHands 文档 https://docs.all-hands.dev/；核验日期 2026-12-16（D01-new-018）

## 场景拆解与工程边界：OpenHands 选型速查：审计证据…（D01-new-018）

围绕「OpenHands 选型速查：审计证据、合规与许可与协议调试工作流」（记录 D01-new-018），工程对象是 OpenHands（LwIP/TCP 协议栈与 Socket 排错场景），本轮用审计证据、合规与许可把现象、证据与验收拆成可复跑步骤，种子 2755 示例：帧长 123 B、CRC16=0x9BD3、RSSI -45 dBm、退避 1 s、输入约 1675 token/输出约 475 token（示例单价折算 USD 0.001073）。（记录 S2755-3308/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S2755-3308/2）

复核 D01-new-018 时逐字确认：抓包/日志输出脱敏且不含 token 或密码（S2755-3308）。复核 D01-new-018 时逐字确认：按最小权限配置规则/沙箱并测试越界（S2755-3308）。对 D01-new-018 的验收而言，工具身份：OpenHands 属于开源自主编码代理平台，厂商 All Hands AI，适用版本 2026-12 当前稳定版（D01-new-018）；核对通过后登记 S2755-3308。

把上述事实落到 LwIP/TCP 协议栈与 Socket 排错场景：计费事实：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本。（D01-new-018），最终以 `docker run 启动 OpenHands 镜像` 输出复核（D01-new-018 / S2755-3308）。把上述事实落到 LwIP/TCP 协议栈与 Socket 排错场景：数据条款：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。（D01-new-018），最终以 `docker run 启动 OpenHands 镜像` 输出复核（D01-new-018 / S2755-3308）。示例值核对行（D01-new-018 / S2755-3308）：123 B、CRC16=0x9BD3、-45 dBm、退避 1 s、token 1675/475、费用 USD 0.001073（补充：见「OpenHands 选型速查：审计证据、合规与许可与协议调试工作流」）。

事实依据来自 OpenHands 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…。（记录 S2755-3308/3） 完成后把本页 D01-new-018 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S2755-3308/4）

具体到 D01-new-018：平台与模型：Linux/macOS（Docker）；Web UI 与 CLI；支持任意 LiteLLM 兼容模型（OpenAI/Anthropic/本地等）。（D01-new-018）。面向 LwIP/TCP 协议栈与 Socket 排错，权限与沙箱：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录。（D01-new-018）；若偏差超阈值，按 D01-new-018 的步骤回退（S2755-3308）。记录 D01-new-018 的关键前提：官方来源：OpenHands 文档 https://docs.all-hands.dev/；核验日期 2026-12-16（D01-new-018）；对应 S2755-3308 的证据文件。示例值核对行（D01-new-018 / S2755-3308）：123 B、CRC16=0x9BD3、-45 dBm、退避 1 s、token 1675/475、费用 USD 0.001073（补充：见「OpenHands 选型速查：审计证据、合规与许可与协议调试工作流」）。

把「OpenHands 选型速查：审计证据、合规与许可与协议调试工作流」当作一次可复跑的小工程（D01-new-018）：对象 OpenHands（LwIP/TCP 协议栈与 Socket 排错场景），关键约束 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，并用审计证据、合规与许可固定变量。（记录 S2755-3308/5） 编号 S2755-3308（D01-new-018）的算例条件：CRC16=0x9BD3，帧长 123 B，信号 -45 dBm，重试退避 1 s，预算 1675+475 token（USD 0.001073）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「OpenHands 选型速查：审计证据、合规与许可与协议调试工作流」）。（记录 S2755-3308/6）

工作底稿里应保留这一条：LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK（D01-new-018 / S2755-3308）（补充：见「OpenHands 选型速查：审计证据、合规与许可与协议调试工作流」）。在执行记录中补充：串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入，并由 D01-new-018 的验收清单核对（S2755-3308）。在 D01-new-018 的核查（编号 S2755-3308）中，典型故障现象：recv 长期返回 0 或 EAGAIN。

## 操作要点（8 条）（D01-new-018）

1. **范围与完成定义。** 「OpenHands 选型速查：审计证据、合规与许可与协议调试工作流」的第一约束是边界：对象 OpenHands（LwIP/TCP 协议栈与 Socket 排错场景），方法审计证据、合规与许可，禁止把示例值当实测，任何范围外优化另立任务。记录 D01-new-018：对象 OpenHands（LwIP/TCP 协议栈与 Socket 排错场景），方法审计证据、合规与许可，验收命令 `docker run 启动 OpenHands 镜像`。
2. **输入证据与上下文。** 把 OpenHands 文档的适用版本、章节与本地 `docker run 启动 OpenHands 镜像` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-18-audit-license，来源锚点 OpenHands 文档，算例/预算种子 2755 示例：帧长 123 B、CRC16=0x9BD3、RSSI -45 dBm、退避 1 s、输入约 1675 token/输出约 475 token（示例单价折算 USD 0.001073）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 2755 示例：帧长 123 B、CRC16=0x9BD3、RSSI -45 dBm、退避 1 s、输入约 1675 token/输出约 475 token（示例单价折算 USD 0.001073） 仅用于说明计算口径。核验口径 D01-new-018：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D01-new-018：先执行 `docker run 启动 OpenHands 镜像` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D01-new-018）：核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D01-new-018）：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime…；次级风险自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 2755 示例：帧长 123 B、CRC16=0x9BD3、RSSI -45 dBm、退避 1 s、输入约 1675 token/输出约 475 token（示例单价折算 USD 0.001073） 记录。边界记录（D01-new-018）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `docker run 启动 OpenHands 镜像` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D01-new-018）：下次重跑 `docker run 启动 OpenHands 镜像`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D01-new-018）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与审计证据、合规与许可的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-018）（补充：见「OpenHands 选型速查：审计证据、合规与许可与协议调试工作流」）。

```bash
docker run 启动 OpenHands 镜像
CLI 使用 openhands 命令
config.toml 配置模型、runtime 与 sandbox 设置。
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
# 证据保存与校验：种子 2755 示例：帧长 123 B、CRC16=0x9BD3、RSSI -45 dBm、退避 1 s、输入约 1675 token/输出约 475 token（示例单价折算 USD 0.001073）
sha256sum evidence_D01-new-018.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-018）

```json
{
  "tool": "OpenHands",
  "version": "2026-12 当前稳定版",
  "aspect": "审计证据、合规与许可",
  "price_reviewed_at": "2026-12-16",
  "permission": "所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录。",
  "data_terms": "自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。",
  "limit": "代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建，长任务可压缩。"
}
```

## 检查维度对照（D01-new-018）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「OpenHands 选型速查：审计证据…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「OpenHands 选型速查：审计证据…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「OpenHands 选型速查：审计证据…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「OpenHands 选型速查：审计证据…」核对：核验 OpenHands 官方价格/版本/许可/数据条款… | 是否满足「核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `docker run 启动 OpenHands 镜像` 输出/日志 | 通过 / 需复核（D01-new-018） |
| 检查维度 5 | 「OpenHands 选型速查：审计证据…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `docker run 启动 OpenHands 镜像` 输出/日志 | 通过 / 需复核（D01-new-018） |

## token/重试预算表（D01-new-018）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1675 token / 输出约 475 token | 按示例单价折算 USD 0.001073；种子 2755 示例：帧长 123 B、CRC16=0x9BD3、RSSI -45 dBm、退避 1 s、输入约 1675 token/输出约 475 token（示例单价折算 USD 0.001073） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -45 dBm，帧长 123 B，CRC16=0x9BD3 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-018 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D01-new-018）

- **误区 1：** 把「所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-018）。纠正：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。（记录 D01-new-018）。
- **误区 2：** 未核对版本与来源就引用参数：OpenHands 文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D01-new-018）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D01-new-018）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖自托管时数据留在自有容器与数据库，模型请求发往所选 provider…，必须保留失败输出与 diff（D01-new-018）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-018）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2755 示例：帧长 123 B、CRC16=0x9BD3、RSSI -45 dBm、退避 1 s、输入约 1675 token/输出约 475 token（示例单价折算 USD 0.001073） 仅作口径说明，上板需仪器与环境记录（D01-new-018）。纠正：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime…（记录 D01-new-018）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-018）。纠正：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。（记录 D01-new-018）。

## 验收检查清单（D01-new-018）

- [ ] 核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-018）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-018）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-018）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-018）
- [ ] 命令可复制复跑并记录退出码（D01-new-018）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-018）
- [ ] 已保存 `docker run 启动 OpenHands 镜像` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-018）
- [ ] 已核对 OpenHands 文档的适用版本/章节并标注来源（D01-new-018）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-018）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-018）

## 关联页面（D01-new-018）

- 配套深化页：[r05-deepen-018-tool-18-audit-license-failure-postmortem.md](r05-deepen-018-tool-18-audit-license-failure-postmortem.md)
- 同模块关联：[r05-025-tool-25-egress-offline.md](r05-025-tool-25-egress-offline.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与核验日期（D01-new-018）

以下来源用于「OpenHands 选型速查：审计证据、合规与许可与协议调试工作…」 口径核对（记录 D01-new-018），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-018）
- OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-018）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-018）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-018）

---

**上一篇**：[面向联网固件团队的 Goose 团队席位、成本与退出迁移核对](./r05-017-tool-17-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Devin 在 Wi-Fi/BLE/MQTT 项目中的版本升级回归要点](./r05-019-tool-19-upgrade-regression.md)
