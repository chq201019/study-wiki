---
title: "dsh (DeepSeek Harness) 团队策略、成本与退出迁移拆分与验收：LwIP/TCP案例"
description: "围绕 dsh (DeepSeek Harness) 的团队策略、成本与退出迁移：团队使用代理的席位/配额/审计策略、成本计量与供应商迁移退出路径，结合 LwIP/TCP 协议栈与 Socket 排错调试给出命令、权限边界、失败回退与可复现验证（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "DeepSeek 开放平台文档 · https://api-docs.deepseek.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "DeepSeek 定价 · https://api-docs.deepseek.com/quick_start/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# dsh (DeepSeek Harness) 团队策略、成本与退出迁移拆分与验收：LwIP/TCP案例

「dsh (DeepSeek Harness) 团队策略、成本与退出迁移拆分与验收：LwIP/TCP案例」不假设读者已记住手册细节，因此把对象「dsh (DeepSeek Harness)（LwIP/TCP 协议栈与 Socket 排错场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-015）。本页按团队策略、成本与退出迁移组织：验收命令为 `npm i -g @deepseek-ai/dsh（包名以官方为准）`，通过标准为「核验 dsh (DeepSeek Harness) 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 5491 示例：帧长 99 B、CRC16=0x2F83、RSSI -86 dBm、退避 2 s、输入约 1611 token/输出约 331 token（示例单价折算 USD 0.00088）。

## 场景事实卡：dsh (DeepSeek…（D04-new-015）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | dsh (DeepSeek Harness)（LwIP/TCP 协议栈与 Socket 排错场景） · 记录 D04-new-015 |
| 主题焦点 | 围绕 dsh (DeepSeek Harness) 的团队策略、成本与退出迁移：团队使用代理的席位/配额/审计策略、成本计量与供应商迁移退出路径，结合 LwIP/TCP 协议栈与 Socket 排错调试给出命令… · 记录 D04-new-015 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D04-new-015 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D04-new-015 |
| 主验证命令 | `npm i -g @deepseek-ai/dsh（包名以官方为准）` · 记录 D04-new-015 |
| 验收指标 | 核验 dsh (DeepSeek Harness) 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-015 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D04-new-015 |

## 寄存器与命令速查：dsh (DeepSeek Harness)…（D04-new-015）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D04-new-015） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5491 示例：帧长 99 B、CRC16=0x2F83、RSSI -86 dBm、退避 2 s、输入约 1611 token/输出约 331 token（示例单价折算 USD 0.00088） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-015 的版本、链接与复查周期 |

## 10 条具体事实（D04-new-015）

- **事实 1：** 工具身份：dsh (DeepSeek Harness) 属于终端 / Web / headless 编码代理，厂商 DeepSeek，适用版本 2026-12 当前版本（D04-new-015）
- **事实 2：** 计费事实：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出 token 计费，缓存命中价更低；套餐与折扣以官网为准。（D04-new-015）
- **事实 3：** 许可事实：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。（D04-new-015）
- **事实 4：** 数据条款：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练、日志留存期限与所在区域，敏感代码需脱敏或走本地模型。（D04-new-015）
- **事实 5：** 上下文限制：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI 与脚本化闭环。（D04-new-015）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、Web 与 headless 三种 profile；围绕 DeepSeek 模型生态，可扩展插件与工具。（D04-new-015）
- **事实 7：** 命令示例：`npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh --version。`（D04-new-015）
- **事实 8：** 权限与沙箱：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载。（D04-new-015）
- **事实 9：** 补充能力与网络调试映射：profile 分层将基础插件、团队工具与个人偏好叠加；headless 单任务适合接入脚本与 CI，输出可作为验收证据。；本页角度团队策略、成本与退出迁移，场景 LwIP/TCP 协议栈与 Socket 排错（D04-new-015）
- **事实 10：** 官方来源：DeepSeek 开放平台文档 https://api-docs.deepseek.com/；核验日期 2026-12-16（D04-new-015）

## 场景说明与限制条件：dsh (DeepSeek…（D04-new-015）

面向 LwIP/TCP 协议栈与 Socket 排错的「dsh (DeepSeek Harness) 团队策略、成本与退出迁移拆分与验收：LwIP/TCP案例」（D04-new-015）：先列团队策略、成本与退出迁移的输入/输出与判定阈值，再运行 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 对照结果（补充：见「dsh (DeepSeek Harness) 团队策略、成本与退出迁移拆分与验收：LwIP/TCP案例」）。（记录 S5491-8265/1） 如果 DeepSeek 开放平台文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S5491-8265/2）

把以下内容写入 D04-new-015 的复现记录：上下文限制：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI 与脚本化闭环。（D04-new-015）（S5491-8265）。对 D04-new-015 的验收而言，命令示例：`npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh --version。`（D04-new-015）；核对通过后登记 S5491-8265。对 D04-new-015 的验收而言，补充能力与网络调试映射：profile 分层将基础插件、团队工具与个人偏好叠加；headless 单任务适合接入脚本与 CI，输出可作为验收证据。；本页角度团队策略、成本与退出迁移，场景 LwIP/TCP 协议栈与 Socket 排错（D04-new-015）；核对通过后登记 S5491-8265。

面向 LwIP/TCP 协议栈与 Socket 排错，官方来源：DeepSeek 开放平台文档 https://api-docs.deepseek.com/；核验日期 2026-12-16（D04-new-015）；若偏差超阈值，按 D04-new-015 的步骤回退（S5491-8265）。结合 LwIP/TCP 协议栈与 Socket 排错的现场条件，LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK；在 D04-new-015 中以 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 复验并登记 S5491-8265。示例值核对行（D04-new-015 / S5491-8265）：99 B、CRC16=0x2F83、-86 dBm、退避 2 s、token 1611/331、费用 USD 0.00088。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「dsh (DeepSeek Harness) 团队策略、成本与退出迁移拆分与验收：LwIP/TCP案例」）。（记录 S5491-8265/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D04-new-015 记录不得只留结论。（记录 S5491-8265/4）

现场记录要点：串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入；填写时附上 D04-new-015 与编号 S5491-8265。从风险控制角度，典型故障现象：recv 长期返回 0 或 EAGAIN；在 D04-new-015 中把它写成失败注入或回归用例（S5491-8265）。检查 D04-new-015 时不要漏掉：日志样例：E (14200) tcp: esp_transport_read: sock=54 select timeout=1000；把它对应到编号 S5491-8265 的命令输出。记录 D04-new-015/S5491-8265 的示例参数：99 B 帧、0x2F83 校验、-86 dBm、2 s 退避、1611/331 token（USD 0.00088）。

面向 LwIP/TCP 协议栈与 Socket 排错的「dsh (DeepSeek Harness) 团队策略、成本与退出迁移拆分与验收：LwIP/TCP案例」（D04-new-015）：先列团队策略、成本与退出迁移的输入/输出与判定阈值，再运行 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 对照结果（补充：见「dsh (DeepSeek Harness) 团队策略、成本与退出迁移拆分与验收：LwIP/TCP案例」）。（记录 S5491-8265/5） 示例值核对行（D04-new-015 / S5491-8265）：99 B、CRC16=0x2F83、-86 dBm、退避 2 s、token 1611/331、费用 USD 0.00088。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「dsh (DeepSeek Harness) 团队策略、成本与退出迁移拆分与验收：LwIP/TCP案例」）。（记录 S5491-8265/6）

围绕 D04-new-015，日志样例：E (16200) lwip: mem_malloc: could not allocate pbuf；该条对应记录编号 S5491-8265。结合团队策略、成本与退出迁移，DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练…；若与预期不符，按 S5491-8265 回到原始证据定位（D04-new-015）。把以下内容写入 D04-new-015 的复现记录：把工具默认权限当最小授权，未审查外发与记录（S5491-8265）。

## 操作要点（8 条）（D04-new-015）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 的退出码/摘要，再决定是否修改配置或代码。记录 D04-new-015：对象 dsh (DeepSeek Harness)（LwIP/TCP 协议栈与 Socket 排错场景），方法团队策略、成本与退出迁移，验收命令 `npm i -g @deepseek-ai/dsh（包名以官方为准）`。
2. **输入证据与上下文。** 把 DeepSeek 开放平台文档的适用版本、章节与本地 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-15-team-cost-exit，来源锚点 DeepSeek 开放平台文档，算例/预算种子 5491 示例：帧长 99 B、CRC16=0x2F83、RSSI -86 dBm、退避 2 s、输入约 1611 token/输出约 331 token（示例单价折算 USD 0.00088）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 5491 示例：帧长 99 B、CRC16=0x2F83、RSSI -86 dBm、退避 2 s、输入约 1611 token/输出约 331 token（示例单价折算 USD 0.00088） 仅用于说明计算口径。核验口径 D04-new-015：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D04-new-015：先执行 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 dsh (DeepSeek Harness) 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D04-new-015）：核验 dsh (DeepSeek Harness) 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D04-new-015）：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…；次级风险 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练…。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D04-new-015）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D04-new-015）：下次重跑 `npm i -g @deepseek-ai/dsh（包名以官方为准）`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D04-new-015）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与团队策略、成本与退出迁移的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-015）。

```bash
npm i -g @deepseek-ai/dsh（包名以官方为准）
dsh tui
dsh web
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
# 证据保存与校验：种子 5491 示例：帧长 99 B、CRC16=0x2F83、RSSI -86 dBm、退避 2 s、输入约 1611 token/输出约 331 token（示例单价折算 USD 0.00088）
sha256sum evidence_D04-new-015.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-015）

```json
{
  "tool": "dsh (DeepSeek Harness)",
  "version": "2026-12 当前版本",
  "aspect": "团队策略、成本与退出迁移",
  "price_reviewed_at": "2026-12-16",
  "permission": "按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载。",
  "data_terms": "DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练、日志留存期限与所在区域，敏感代码需脱敏或走本地模型…",
  "limit": "上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI 与脚本化闭环。"
}
```

## 检查维度对照（D04-new-015）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「dsh (DeepSeek Harness)…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「dsh (DeepSeek Harness)…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「dsh (DeepSeek Harness)…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「dsh (DeepSeek Harness)…」核对：核验 dsh (DeepSeek Harness) 官方价格/版本… | 是否满足「核验 dsh (DeepSeek Harness) 官方价格/版本/许可/数据条款…」 | 命令 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 输出/日志 | 通过 / 需复核（D04-new-015） |
| 检查维度 5 | 「dsh (DeepSeek Harness)…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 输出/日志 | 通过 / 需复核（D04-new-015） |

## 预算、重试与时间口径（D04-new-015）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1611 token / 输出约 331 token | 按示例单价折算 USD 0.00088；种子 5491 示例：帧长 99 B、CRC16=0x2F83、RSSI -86 dBm、退避 2 s、输入约 1611 token/输出约 331 token（示例单价折算 USD 0.00088） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -86 dBm，帧长 99 B，CRC16=0x2F83 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-015 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D04-new-015）

- **误区 1：** 把「按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-015）。纠正：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练…（记录 D04-new-015）。
- **误区 2：** 未核对版本与来源就引用参数：DeepSeek 开放平台文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D04-new-015）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D04-new-015）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 DeepSeek API 的数据处理按 DeepSeek…，必须保留失败输出与 diff（D04-new-015）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-015）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5491 示例：帧长 99 B、CRC16=0x2F83、RSSI -86 dBm、退避 2 s、输入约 1611 token/输出约 331 token（示例单价折算 USD 0.00088） 仅作口径说明，上板需仪器与环境记录（D04-new-015）。纠正：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…（记录 D04-new-015）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-015）。纠正：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练…（记录 D04-new-015）。

## 交付前自查（D04-new-015）

- [ ] 核验 dsh (DeepSeek Harness) 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-015）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-015）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-015）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-015）
- [ ] 命令可复制复跑并记录退出码（D04-new-015）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-015）
- [ ] 已保存 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-015）
- [ ] 已核对 DeepSeek 开放平台文档的适用版本/章节并标注来源（D04-new-015）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-015）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-015）

## 相关条目（D04-new-015）

- 配套深化页：[r05-deepen-015-tool-15-team-cost-exit-handoff.md](r05-deepen-015-tool-15-team-cost-exit-handoff.md)
- 同模块关联：[r05-018-tool-18-noninteractive-multifile.md](r05-018-tool-18-noninteractive-multifile.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 来源与口径核对（D04-new-015）

以下来源用于「dsh (DeepSeek Harness) 团队策略…」 口径核对（记录 D04-new-015），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- DeepSeek 开放平台文档：[https://api-docs.deepseek.com/](https://api-docs.deepseek.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-015）
- DeepSeek 定价：[https://api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-015）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-015）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-015）

---

**上一篇**：[在CoAP 与 Thread/Matter 入网调试中核验 opencode 的Hooks 门禁](./r05-014-tool-14-hooks-gates.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地](./r05-016-tool-16-config-rule.md)
