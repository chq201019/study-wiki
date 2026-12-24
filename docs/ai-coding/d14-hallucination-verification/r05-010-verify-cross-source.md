---
title: "LwIP/TCP项目多来源交叉核验指南"
description: "用官方手册、SDK 源码/头文件、实测抓包三方交叉核验结论；结合 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# LwIP/TCP项目多来源交叉核验指南

「LwIP/TCP项目多来源交叉核验指南」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-new-010）。本页按多来源交叉核验组织：验收命令为 `sha256sum manual.pdf && git -C $IDF_PATH rev-parse --short HEAD`，通过标准为「来源分级明确」，核验日期 2026-12-16；算例口径种子 5123 示例：帧长 91 B、CRC16=0x4113、RSSI -48 dBm、退避 8 s、输入约 1243 token/输出约 443 token（示例单价折算 USD 0.000904）。

## 工程锚点表：LwIP/TCP项目多来源交叉核验指南（D14-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D14-new-010 |
| 主题焦点 | 用官方手册、SDK 源码/头文件、实测抓包三方交叉核验结论；结合 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) /… · 记录 D14-new-010 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D14-new-010 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D14-new-010 |
| 主验证命令 | `sha256sum manual.pdf && git -C $IDF_PATH rev-parse --short HEAD` · 记录 D14-new-010 |
| 验收指标 | 来源分级明确 · 记录 D14-new-010 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D14-new-010 |

## 协议参数与错误码速查：LwIP/TCP项目多来源交叉核验指南（D14-new-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D14-new-010） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5123 示例：帧长 91 B、CRC16=0x4113、RSSI -48 dBm、退避 8 s、输入约 1243 token/输出约 443 token（示例单价折算 USD 0.000904） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-new-010 的版本、链接与复查周期 |

## 具体事实（10 项）（D14-new-010）

- **事实 1：** 优先级：官方规范/手册 > 官方 SDK 源码/头文件 > 实测抓包 > 二手博客/模型记忆。（D14-new-010）
- **事实 2：** 来源冲突时列出差异、版本与适用条件，不能简单挑一个。（D14-new-010）
- **事实 3：** 至少两方一致才作为高置信结论；单方结论标注待复核。（D14-new-010）
- **事实 4：** 记录核验证据路径/命令与日期，便于复查。（D14-new-010）
- **事实 5：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D14-new-010）
- **事实 6：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D14-new-010）
- **事实 7：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D14-new-010）
- **事实 8：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D14-new-010）
- **事实 9：** 用官方手册、SDK 源码/头文件、实测抓包三方交叉核验结论：本页采用 LwIP/TCP 协议栈与 Socket 排错作为落地对象，示例值均标注条件（D14-new-010）
- **事实 10：** 种子 5123 示例：帧长 91 B、CRC16=0x4113、RSSI -48 dBm、退避 8 s、输入约 1243 token/输出约 443 token（示例单价折算 USD 0.000904）（D14-new-010）

## 问题背景与适用边界：LwIP/TCP项目多来源交叉核验指南（D14-new-010）

「LwIP/TCP项目多来源交叉核验指南」（D14-new-010）不假设读者记住手册细节，先把 LwIP/TCP 协议栈与 Socket 排错的寄存器/协议字段与多来源交叉核验的观测点放到同一证据目录。（记录 S5123-1836/1） 风险前置检查：只信博客/模型记忆；同时避免忽略版本差异。两项都要写成失败注入或回归用例（补充：见「LwIP/TCP项目多来源交叉核验指南」）。（记录 S5123-1836/2）

复核 D14-new-010 时逐字确认：日志样例：E (16200) lwip: mem_malloc: could not allocate pbuf（S5123-1836）。在 D14-new-010 的核查（编号 S5123-1836）中，对同一事实找 ≥2 个独立来源。复核 D14-new-010 时逐字确认：来源冲突时列出差异、版本与适用条件，不能简单挑一个。（D14-new-010）（S5123-1836）。

执行多来源交叉核验时注意：至少两方一致才作为高置信结论；单方结论标注待复核。（D14-new-010）；最终由 D14-new-010 的清单核验（S5123-1836）。面向 LwIP/TCP 协议栈与 Socket 排错，IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440（补充：见「LwIP/TCP项目多来源交叉核验指南」）。（D14-new-010）；若偏差超阈值，按 D14-new-010 的步骤回退（S5123-1836）。本页 S5123-1836 复算样例：0x4113（CRC16）、91 B 载荷、-48 dBm、8 s、1243/443 token、USD 0.000904，记录于 D14-new-010（补充：见「LwIP/TCP项目多来源交叉核验指南」）。

如果 lwIP 2.1.x 官方文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「LwIP/TCP项目多来源交叉核验指南」）。（记录 S5123-1836/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 LwIP/TCP 协议栈与 Socket 排错故障先读本页清单避免重复踩坑。（记录 S5123-1836/4）

围绕 D14-new-010，recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D14-new-010）；该条对应记录编号 S5123-1836。从风险控制角度，用官方手册、SDK 源码/头文件、实测抓包三方交叉核验结论：本页采用 LwIP/TCP 协议栈与 Socket 排错作为落地对象，示例值均标注条件（D14-new-010）；在 D14-new-010 中把它写成失败注入或回归用例（S5123-1836）。复核清单第 D14-new-010 项：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B（编号 S5123-1836）。本页 S5123-1836 复算样例：0x4113（CRC16）、91 B 载荷、-48 dBm、8 s、1243/443 token、USD 0.000904，记录于 D14-new-010（补充：见「LwIP/TCP项目多来源交叉核验指南」）。

本页 D14-new-010 的讨论边界限定在 LwIP/TCP 协议栈与 Socket 排错：不做无关 refactor，只围绕多来源交叉核验收集可验证证据，种子 5123 示例：帧长 91 B、CRC16=0x4113、RSSI -48 dBm、退避 8 s、输入约 1243 token/输出约 443 token（示例单价折算 USD 0.000904）。（记录 S5123-1836/5） 本页 D14-new-010 的种子算例（S5123-1836）：帧长 91 B、CRC16=0x4113、RSSI -48 dBm、退避 8 s、输入约 1243 token/输出约 443 token（USD 0.000904）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「LwIP/TCP项目多来源交叉核验指南」）。（记录 S5123-1836/6）

在 D14-new-010 的核查（编号 S5123-1836）中，握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms。从风险控制角度，典型故障现象：connect 返回 -1 errno=11/ECONNREFUSED；在 D14-new-010 中把它写成失败注入或回归用例（S5123-1836）。具体到 D14-new-010：典型故障现象：大包发送卡住/半包解析错。

## 实践要点速览（8 条）（D14-new-010）

1. **范围与完成定义。** 处理「LwIP/TCP项目多来源交叉核验指南」时先固定完成定义：以 `sha256sum manual.pdf && git -C $IDF_PATH rev-parse --short HEAD` 复跑并满足「来源分级明确」，改动范围限定在 LwIP/TCP 协议栈与 Socket 排错，不顺手修改无关模块。记录 D14-new-010：对象 LwIP/TCP 协议栈与 Socket 排错，方法多来源交叉核验，验收命令 `sha256sum manual.pdf && git -C $IDF_PATH rev-parse --short HEAD`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 verify-cross-source，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 5123 示例：帧长 91 B、CRC16=0x4113、RSSI -48 dBm、退避 8 s、输入约 1243 token/输出约 443 token（示例单价折算 USD 0.000904）。
3. **事实参数与口径。** 引用官方来源 lwIP 2.1.x 官方文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D14-new-010：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `sha256sum manual.pdf && git -C $IDF_PATH rev-parse --short HEAD` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D14-new-010：先执行 `sha256sum manual.pdf && git -C $IDF_PATH rev-parse --short HEAD` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D14-new-010）：来源分级明确；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D14-new-010）：只信博客/模型记忆；次级风险忽略版本差异。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D14-new-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D14-new-010）：下次重跑 `sha256sum manual.pdf && git -C $IDF_PATH rev-parse --short HEAD`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D14-new-010）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与多来源交叉核验的路径改写后执行，输出与版本需保存到证据目录（记录 D14-new-010）。

```bash
sha256sum manual.pdf && git -C $IDF_PATH rev-parse --short HEAD
grep -n 'CONFIG_LWIP_TCP_MSS' sdkconfig
tshark -r cap.pcap -Y 'tcp.len == 0'
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
# 证据保存与校验：种子 5123 示例：帧长 91 B、CRC16=0x4113、RSSI -48 dBm、退避 8 s、输入约 1243 token/输出约 443 token（示例单价折算 USD 0.000904）
sha256sum evidence_D14-new-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-new-010）

```json
{
  "topic": "verify-cross-source",
  "domain": "lwip-tcp",
  "steps": [
    "建立来源分级表与证据清单。",
    "对同一事实找 ≥2 个独立来源。"
  ],
  "checks": [
    "来源分级明确",
    "高置信有 ≥2 来源",
    "冲突有裁决记录"
  ],
  "source": "lwIP 2.1.x 官方文档",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D14-new-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「LwIP/TCP项目多来源交叉核验指南」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「LwIP/TCP项目多来源交叉核验指南」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「LwIP/TCP项目多来源交叉核验指南」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「LwIP/TCP项目多来源交叉核验指南」核对：来源分级明确 | 是否满足「来源分级明确」 | 命令 `sha256sum manual.pdf && git -C \$IDF_PATH… | 通过 / 需复核（D14-new-010） |
| 检查维度 5 | 「LwIP/TCP项目多来源交叉核验指南」核对：高置信有 ≥2 来源 | 是否满足「高置信有 ≥2 来源」 | 命令 `sha256sum manual.pdf && git -C \$IDF_PATH… | 通过 / 需复核（D14-new-010） |

## 时间窗口与预算（D14-new-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1243 token / 输出约 443 token | 按示例单价折算 USD 0.000904；种子 5123 示例：帧长 91 B、CRC16=0x4113、RSSI -48 dBm、退避 8 s、输入约 1243 token/输出约 443 token（示例单价折算 USD 0.000904） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -48 dBm，帧长 91 B，CRC16=0x4113 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-new-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D14-new-010）

- **误区 1：** 把「只信博客/模型记忆」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-new-010）。纠正：忽略版本差异（记录 D14-new-010）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D14-new-010）。纠正：冲突未说明（记录 D14-new-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖忽略版本差异，必须保留失败输出与 diff（D14-new-010）。纠正：证据不可复查（记录 D14-new-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5123 示例：帧长 91 B、CRC16=0x4113、RSSI -48 dBm、退避 8 s、输入约 1243 token/输出约 443 token（示例单价折算 USD 0.000904） 仅作口径说明，上板需仪器与环境记录（D14-new-010）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D14-new-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-new-010）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D14-new-010）。

## 放行检查（D14-new-010）

- [ ] 来源分级明确（D14-new-010）
- [ ] 高置信有 ≥2 来源（D14-new-010）
- [ ] 冲突有裁决记录（D14-new-010）
- [ ] 证据可复现（D14-new-010）
- [ ] 10% 丢包下重连/重试成功（D14-new-010）
- [ ] 任意分片下协议解析 100% 通过（D14-new-010）
- [ ] 已保存 `sha256sum manual.pdf && git -C $IDF_PATH rev-parse --short HEAD` 的原始输出、退出码与版本/日期（2026-12-16…（D14-new-010）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D14-new-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-new-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-new-010）

## 关联阅读（D14-new-010）

- 配套深化页：[r05-deepen-010-verify-cross-source-handoff.md](r05-deepen-010-verify-cross-source-handoff.md)
- 同模块关联：[r05-007-verify-pcap-decode.md](r05-007-verify-pcap-decode.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 引用来源与核验（D14-new-010）

以下来源用于「LwIP/TCP项目多来源交叉核验指南」 口径核对（记录 D14-new-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-010）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-010）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-010）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-010）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-010）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-010）

---

**上一篇**：[专题：公式/单位与算例核验（MQTT/TLS）](./r05-009-verify-formula-unit.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[来源可信度分级：OTA 升级实战](./r05-011-source-grading.md)
