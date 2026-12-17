---
title: "R05 专题：API 弃用与迁移（LwIP/TCP）"
description: "SDK/API 弃用通告后的影响分析与迁移验证；结合 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d20", "round/r05", "维护与误区", "新写", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
round: R05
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

# R05 专题：API 弃用与迁移（LwIP/TCP）

「R05 专题：API 弃用与迁移（LwIP/TCP）」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D20-new-004）。 本页按 API 弃用与迁移 组织：验收命令为 `grep -rn 'deprecated_api' src/`，通过标准为「使用清单与映射完整」，核验日期 2026-12-16；算例口径 种子 622 示例：帧长 30 B、CRC16=0xAC0E、RSSI -57 dBm、退避 4 s、输入约 942 token/输出约 262 token（示例单价折算 USD 0.000597）。

## 工程锚点表：R05 专题：API 弃用与迁移…（D20-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D20-new-004 |
| 主题焦点 | SDK/API 弃用通告后的影响分析与迁移验证；结合 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) /… · 记录 D20-new-004 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D20-new-004 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D20-new-004 |
| 主验证命令 | `grep -rn 'deprecated_api' src/` · 记录 D20-new-004 |
| 验收指标 | 使用清单与映射完整 · 记录 D20-new-004 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D20-new-004 |

## 协议字段与现象速查：R05 专题：API 弃用与迁移（LwIP…（D20-new-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D20-new-004） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 622 示例：帧长 30 B、CRC16=0xAC0E、RSSI -57 dBm、退避 4 s、输入约 942 token/输出约 262 token（示例单价折算 USD 0.000597） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D20-new-004 的版本、链接与复查周期 |

## 事实与参数记录（D20-new-004）

- **事实 1：** 建立 API 使用清单（函数/字段/配置项）并与弃用列表比对。（D20-new-004）
- **事实 2：** 逐项确定替代 API、行为差异与最小版本要求。（D20-new-004）
- **事实 3：** 迁移后跑单元/集成/弱网回归，检查编译警告。（D20-new-004）
- **事实 4：** 临时兼容层标注到期时间，不永久保留。（D20-new-004）
- **事实 5：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D20-new-004）
- **事实 6：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D20-new-004）
- **事实 7：** recv() 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D20-new-004）
- **事实 8：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D20-new-004）
- **事实 9：** SDK/API 弃用通告后的影响分析与迁移验证：本页采用 LwIP/TCP 协议栈与 Socket 排错 作为落地对象，示例值均标注条件（D20-new-004）
- **事实 10：** 种子 622 示例：帧长 30 B、CRC16=0xAC0E、RSSI -57 dBm、退避 4 s、输入约 942 token/输出约 262 token（示例单价折算 USD 0.000597）（D20-new-004）

## 场景拆解与工程边界：R05 专题：API 弃用与迁移…（D20-new-004）

对「R05 专题：API 弃用与迁移（LwIP/TCP）」而言（D20-new-004），最省时间的顺序是先核对 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，再按 API 弃用与迁移 执行并保留 `grep -rn 'deprecated_api' src/` 的原始输出。（记录 S0622-8520/1） 操作时先读 lwIP 2.1.x 官方文档 的版本与章节，再对照本地 `grep -rn 'deprecated_api' src/` 输出；若结果不符，回到 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 检查配置差异。（记录 S0622-8520/2）

将 逐项确定替代 API、行为差异与最小版本要求。（D20-new-004） 列为 D20-new-004 的必填证据（编号 S0622-8520）。 复核 D20-new-004 时逐字确认：临时兼容层标注到期时间，不永久保留。（D20-new-004）（S0622-8520）。 本页证据要求写明：TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D20-new-004），并据此记录 S0622-8520。

面向 LwIP/TCP 协议栈与 Socket 排错，recv() 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D20-new-004）；若偏差超阈值，按 D20-new-004 的步骤回退（S0622-8520）。 针对 API 弃用与迁移 的落地：SDK/API 弃用通告后的影响分析与迁移验证：本页采用 LwIP/TCP 协议栈与 Socket 排错 作为落地对象，示例值均标注条件（D20-new-004）；把 D20-new-004 的判定结果写入 S0622-8520。 本页 D20-new-004 的种子算例（S0622-8520）：帧长 30 B、CRC16=0xAC0E、RSSI -57 dBm、退避 4 s、输入约 942 token/输出约 262 token（USD 0.000597）（补充：见「R05 专题：API 弃用与迁移（LwIP/TCP）」）。

事实依据来自 lwIP 2.1.x 官方文档 与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…（补充：见「R05 专题：API 弃用与迁移（LwIP/TCP）」）。（记录 S0622-8520/3） 最终交付包含：证据包、命令记录、种子 622 示例：帧长 30 B、CRC16=0xAC0E、RSSI -57 dBm、退避 4 s、输入约 942 token/输出约 262 token（示例单价折算 USD 0.000597） 的预算说明、风险清单与验收签字。（记录 S0622-8520/4）

工作底稿里应保留这一条：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B（D20-new-004 / S0622-8520）。 结合 API 弃用与迁移，握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms；若与预期不符，按 S0622-8520 回到原始证据定位（D20-new-004）。 将 典型故障现象：connect 返回 -1 errno=11/ECONNREFUSED 列为 D20-new-004 的必填证据（编号 S0622-8520）。 本页 D20-new-004 的种子算例（S0622-8520）：帧长 30 B、CRC16=0xAC0E、RSSI -57 dBm、退避 4 s、输入约 942 token/输出约 262 token（USD 0.000597）（补充：见「R05 专题：API 弃用与迁移（LwIP/TCP）」）。

「R05 专题：API 弃用与迁移（LwIP/TCP）」（D20-new-004）不假设读者记住手册细节，先把 LwIP/TCP 协议栈与 Socket 排错 的寄存器/协议字段与 API 弃用与迁移 的观测点放到同一证据目录。（记录 S0622-8520/5） 本页 S0622-8520 复算样例：0xAC0E（CRC16）、30 B 载荷、-57 dBm、4 s、942/262 token、USD 0.000597，记录于 D20-new-004。 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「R05 专题：API 弃用与迁移（LwIP/TCP）」）。（记录 S0622-8520/6）

检查 D20-new-004 时不要漏掉：典型故障现象：大包发送卡住/半包解析错；把它对应到编号 S0622-8520 的命令输出。 面向 LwIP/TCP 协议栈与 Socket 排错 的交叉验证：日志样例：W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3，与 S0622-8520 对应的日志/抓包时间窗一并归档（D20-new-004）。 具体到 D20-new-004：忽略弃用警告直到编译失败。

## 实践要点速览（8 条）（D20-new-004）

1. **范围与完成定义。** 处理「R05 专题：API 弃用与迁移（LwIP/TCP）」时先固定完成定义：以 `grep -rn 'deprecated_api' src/` 复跑并满足「使用清单与映射完整」，改动范围限定在 LwIP/TCP 协议栈与 Socket 排错，不顺手修改无关模块。 记录 D20-new-004：对象 LwIP/TCP 协议栈与 Socket 排错，方法 API 弃用与迁移，验收命令 `grep -rn 'deprecated_api' src/`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 api-deprecation，来源锚点 lwIP 2.1.x 官方文档，算例/预算 种子 622 示例：帧长 30 B、CRC16=0xAC0E、RSSI -57 dBm、退避 4 s、输入约 942 token/输出约 262 token（示例单价折算 USD 0.000597）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 622 示例：帧长 30 B、CRC16=0xAC0E、RSSI -57 dBm、退避 4 s、输入约 942 token/输出约 262 token（示例单价折算 USD 0.000597） 仅用于说明计算口径。 核验口径 D20-new-004：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `grep -rn 'deprecated_api' src/` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D20-new-004：先执行 `grep -rn 'deprecated_api' src/` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D20-new-004）：使用清单与映射完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：忽略弃用警告直到编译失败；次级风险：替代 API 行为差异未验证。两者都应写成反例/失败注入并加入回归集。 反例记录（D20-new-004）：忽略弃用警告直到编译失败；次级风险 替代 API 行为差异未验证。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D20-new-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `grep -rn 'deprecated_api' src/` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D20-new-004）：下次重跑 `grep -rn 'deprecated_api' src/`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D20-new-004）

以下命令按 LwIP/TCP 协议栈与 Socket 排错 与 API 弃用与迁移 的路径改写后执行，输出与版本需保存到证据目录（记录 D20-new-004）。

```bash
grep -rn 'deprecated_api' src/
idf.py build 2>&1 | grep -i 'deprecat' | head
pytest -q
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
# 证据保存与校验：种子 622 示例：帧长 30 B、CRC16=0xAC0E、RSSI -57 dBm、退避 4 s、输入约 942 token/输出约 262 token（示例单价折算 USD 0.000597）
sha256sum evidence_D20-new-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D20-new-004）

```json
{
  "topic": "api-deprecation",
  "domain": "lwip-tcp",
  "steps": [
    "扫描代码中使用点与版本要求。",
    "查迁移指南确定替代方案。"
  ],
  "checks": [
    "使用清单与映射完整",
    "编译 0 新弃用警告",
    "回归通过"
  ],
  "source": "lwIP 2.1.x 官方文档",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D20-new-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「R05 专题：API 弃用与迁移（LwIP/TCP）」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「R05 专题：API 弃用与迁移（LwIP/TCP）」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「R05 专题：API 弃用与迁移（LwIP/TCP）」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「R05 专题：API 弃用与迁移（LwIP/TCP）」核对：使用清单与映射完整 | 是否满足「使用清单与映射完整」 | 命令 `grep -rn 'deprecated_api' src/` 输出/日志 | 通过 / 需复核（D20-new-004） |
| 检查维度 5 | 「R05 专题：API 弃用与迁移（LwIP/TCP）」核对：编译 0 新弃用警告 | 是否满足「编译 0 新弃用警告」 | 命令 `grep -rn 'deprecated_api' src/` 输出/日志 | 通过 / 需复核（D20-new-004） |

## 预算、重试与时间口径（D20-new-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 942 token / 输出约 262 token | 按示例单价折算 USD 0.000597；种子 622 示例：帧长 30 B、CRC16=0xAC0E、RSSI -57 dBm、退避 4 s、输入约 942 token/输出约 262 token（示例单价折算 USD 0.000597） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -57 dBm，帧长 30 B，CRC16=0xAC0E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D20-new-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D20-new-004）

- **误区 1：** 把「忽略弃用警告直到编译失败」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D20-new-004）。 纠正：替代 API 行为差异未验证（记录 D20-new-004）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档 的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错 匹配（D20-new-004）。 纠正：兼容层长期堆积（记录 D20-new-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 替代 API 行为差异未验证，必须保留失败输出与 diff（D20-new-004）。 纠正：文档/示例未更新（记录 D20-new-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 622 示例：帧长 30 B、CRC16=0xAC0E、RSSI -57 dBm、退避 4 s、输入约 942 token/输出约 262 token（示例单价折算 USD 0.000597） 仅作口径说明，上板需仪器与环境记录（D20-new-004）。 纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D20-new-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D20-new-004）。 纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D20-new-004）。

## 放行检查（D20-new-004）

- [ ] 使用清单与映射完整（D20-new-004）
- [ ] 编译 0 新弃用警告（D20-new-004）
- [ ] 回归通过（D20-new-004）
- [ ] 兼容层有到期清理（D20-new-004）
- [ ] 10% 丢包下重连/重试成功（D20-new-004）
- [ ] 任意分片下协议解析 100% 通过（D20-new-004）
- [ ] 已保存 `grep -rn 'deprecated_api' src/` 的原始输出、退出码与版本/日期（2026-12-16）（D20-new-004）
- [ ] 已核对 lwIP 2.1.x 官方文档 的适用版本/章节并标注来源（D20-new-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D20-new-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D20-new-004）

## 关联页面（D20-new-004）

- R05 配套深化页：[r05-deepen-004-api-deprecation-handoff.md](r05-deepen-004-api-deprecation-handoff.md)
- 同模块关联：[r05-009-doc-revision-cadence.md](r05-009-doc-revision-cadence.md)
- 跨模块阅读 D03：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)

## 引用来源与核验（D20-new-004）

以下来源用于「R05 专题：API 弃用与迁移（LwIP/TCP）」R05 口径核对（记录 D20-new-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-004）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-004）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-004）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-004）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-004）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-004）
