---
title: "UDP 伪首部校验和主机模型"
description: "主机模型深化实测 udp-checksum：TCP/IP / UDP 校验和；边界与错误注入用例、复现步骤、差异与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r05-005-ipv4-checksum.md"
case_env: "udp-checksum · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "udp-checksum"
sources:
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# UDP 伪首部校验和主机模型

「UDP 伪首部校验和主机模型」不假设读者已记住手册细节，因此把对象「udp-checksum 主机模型实验（LwIP/TCP 协议栈与 Socket 排错）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-deepen-005）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 7678 示例：帧长 126 B、CRC16=0xCA9E、RSSI -73 dBm、退避 8 s、输入约 998 token/输出约 598 token（示例单价折算 USD 0.001017）。

## 输入与约束锚点：UDP 伪首部校验和主机模型（D17-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | udp-checksum 主机模型实验（LwIP/TCP 协议栈与 Socket 排错） · 记录 D17-deepen-005 |
| 主题焦点 | 主机模型深化实测 udp-checksum：TCP/IP / UDP 校验和；边界与错误注入用例、复现步骤、差异与费用口径（非开发板实测） · 记录 D17-deepen-005 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D17-deepen-005 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D17-deepen-005 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-005 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-deepen-005 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D17-deepen-005 |

## 寄存器与命令速查：UDP 伪首部校验和主机模型（D17-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D17-deepen-005） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7678 示例：帧长 126 B、CRC16=0xCA9E、RSSI -73 dBm、退避 8 s、输入约 998 token/输出约 598 token（示例单价折算 USD 0.001017） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-deepen-005 的版本、链接与复查周期 |

## 事实与参数记录（D17-deepen-005）

- **事实 1：** 实测对象：udp-checksum「UDP 伪首部校验和主机模型」，领域 TCP/IP / UDP 校验和，记录 D17-deepen-005
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `udp-checksum` 目录运行
- **事实 4：** diff 事实：+13/-4 行（hunks=4），涉及源码/测试共 38 行
- **事实 5：** 测试事实：修复前 0/5（rc=1），修复后 5/5（rc=0），尾行 PASS 5/5
- **事实 6：** 耗时事实：修复前 37.0 ms，修复后 35.23 ms，合计 72.23 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 70 token、输出估算 132 token，折算 USD 0.000179（示例单价口径）
- **事实 8：** 缺陷与修复：首版只对 UDP 报头+载荷求校验和，漏掉 IPv4 伪首部（源/目的 IP、0、协议号 17、UDP 长度），也不处理结果为 0 时应发送 0xFFFF。修复：拼接伪首部 src+dst+0x00+0x11+length 与 UDP 报文，按 16 位大端反码和计算，结果 0 映射为 0xFFFF。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-deepen-005）
- **事实 10：** 来源与复现：RFC 768 UDP 等 3 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/udp-checksum`，核验日期 2026-12-16（记录 D17-deepen-005）

## 适用场景与风险边界：UDP 伪首部校验和主机模型（D17-deepen-005）

对「UDP 伪首部校验和主机模型」而言（D17-deepen-005），最省时间的顺序是先核对 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，再按网络调试证据链执行并保留 `python3 test_impl.py` 的原始输出。（记录 S7678-0231/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 RFC 768 UDP 的版本与访问日期。（记录 S7678-0231/2）

在 D17-deepen-005 的证据表中补一行：把主机模型实测结果冒充开发板上板实测（编号 S7678-0231）。把以下内容写入 D17-deepen-005 的复现记录：示例值/测试计数与服务端记录不一致（S7678-0231）。记录 D17-deepen-005 的关键前提：修复后目标测试全部通过且输出尾行为 PASS n/n；对应 S7678-0231 的证据文件。

针对网络调试证据链的落地：diff 仅包含必要改动且可逐行解释；把 D17-deepen-005 的判定结果写入 S7678-0231。结合网络调试证据链，保存修复前失败输出与基线耗时；若与预期不符，按 S7678-0231 回到原始证据定位（D17-deepen-005）。对 D17-deepen-005 的预算口径（S7678-0231）：输入 998 token、输出 598 token、折算 USD 0.001017；伴随 0xCA9E/126 B/-73 dBm/8 s 的复算参数（补充：见「UDP 伪首部校验和主机模型」）。

团队复用时把本页的检查清单和模板放入 LwIP/TCP 协议栈与 Socket 排错的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「UDP 伪首部校验和主机模型」）。（记录 S7678-0231/3） 最终交付包含：证据包、命令记录、种子 7678 示例：帧长 126 B、CRC16=0xCA9E、RSSI -73 dBm、退避 8 s、输入约 998 token/输出约 598 token（示例单价折算 USD 0.001017） 的预算说明、风险清单与验收签字。（记录 S7678-0231/4）

现场核对项（D17-deepen-005）：运行测试脚本确认由失败转全部通过，同时保留 S7678-0231 的原始输出。针对网络调试证据链的落地：环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017；把 D17-deepen-005 的判定结果写入 S7678-0231。在 D17-deepen-005 的证据表中补一行：diff 事实：+13/-4 行（hunks=4），涉及源码/测试共 38 行（编号 S7678-0231）。对 D17-deepen-005 的预算口径（S7678-0231）：输入 998 token、输出 598 token、折算 USD 0.001017；伴随 0xCA9E/126 B/-73 dBm/8 s 的复算参数（补充：见「UDP 伪首部校验和主机模型」）。

D17-deepen-005 把「UDP 伪首部校验和主机模型」当作可验证工程：对象 udp-checksum 主机模型实验（LwIP/TCP 协议栈与 Socket 排错），方法网络调试证据链，预算口径种子 7678 示例：帧长 126 B、CRC16=0xCA9E、RSSI -73 dBm、退避 8 s、输入约 998 token/输出约 598 token（示例单价折算 USD 0.001017）。（记录 S7678-0231/5） 本页 S7678-0231 复算样例：0xCA9E（CRC16）、126 B 载荷、-73 dBm、8 s、998/598 token、USD 0.001017，记录于 D17-deepen-005。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「UDP 伪首部校验和主机模型」）。（记录 S7678-0231/6）

复核清单第 D17-deepen-005 项：耗时事实：修复前 37.0 ms，修复后 35.23 ms，合计 72.23 ms（本机墙钟）（编号 S7678-0231）。面向 LwIP/TCP 协议栈与 Socket 排错，缺陷与修复：首版只对 UDP 报头+载荷求校验和，漏掉 IPv4 伪首部（源/目的 IP、0、协议号 17、UDP 长度），也不处理结果为 0 时应发送 0xFFFF。修复：拼接伪首部 src+dst+0x00+0x11+length 与 UDP 报文，按 16 位大端反码和计算，结果 0 映射为 0xFFFF；若偏差超阈值，按 D17-deepen-005 的步骤回退（S7678-0231）。现场记录要点：来源与复现：RFC 768 UDP 等 3 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/udp-checksum`，核验日期 2026-12-16（记录 D17-deepen-005）；填写时附上 D17-deepen-005 与编号 S7678-0231。

## 关键结论与口径（8 条）（D17-deepen-005）

1. **范围与完成定义。** 处理「UDP 伪首部校验和主机模型」时先固定完成定义：以 `python3 test_impl.py` 复跑并满足「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，改动范围限定在 udp-checksum 主机模型实验（LwIP/TCP 协议栈与 Socket 排错），不顺手修改无关模块。记录 D17-deepen-005：对象 udp-checksum 主机模型实验（LwIP/TCP 协议栈与 Socket 排错），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 RFC 768 UDP，噪声日志先裁剪并保留行号。本页输入标识 udp-checksum，来源锚点 RFC 768 UDP，算例/预算种子 7678 示例：帧长 126 B、CRC16=0xCA9E、RSSI -73 dBm、退避 8 s、输入约 998 token/输出约 598 token（示例单价折算 USD 0.001017）。
3. **事实参数与口径。** 参数与寄存器以 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 为准，写清单位、位宽与条件（如 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…）；涉及写 1 清除/只读位需回读确认。核验口径 D17-deepen-005：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D17-deepen-005：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖修复前测试确实失败（rc≠0）且原因与缺陷描述一致与异常路径；保留 `python3 test_impl.py` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D17-deepen-005）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：首版只对 UDP 报头+载荷求校验和，漏掉 IPv4 伪首部（源/目的 IP、0、协议号 17、UDP 长度）…；次级风险：把主机模型实测结果冒充开发板上板实测。两者都应写成反例/失败注入并加入回归集。反例记录（D17-deepen-005）：首版只对 UDP 报头+载荷求校验和，漏掉 IPv4 伪首部（源/目的 IP、0、协议号 17、UDP 长度）…；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D17-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 test_impl.py` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D17-deepen-005）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-deepen-005）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | UDP 伪首部校验和主机模型；领域 TCP/IP / UDP 校验和；记录 D17-deepen-005 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 13 行、删除 4 行（hunks=4）；涉及源码/测试合计 38 行 |
| 测试结果 | 修复前 0/5 通过（rc=1）；修复后 5/5 通过（rc=0）；尾行 `PASS 5/5` |
| 耗时（墙钟） | 修复前 37.0 ms；修复后 35.23 ms；合计 72.23 ms（本机实测） |
| Token/费用口径 | 输入估算 70 token、输出估算 132 token，按示例单价折算 USD 0.000179；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版只对 UDP 报头+载荷求校验和，漏掉 IPv4 伪首部（源/目的 IP、0、协议号 17、UDP 长度），也不处理结果为 0 时应发送 0xFFFF。修复：拼接伪首部 src+dst+0x00+0x11+length 与 UDP 报文，按 16 位大端反码和计算，结果 0 映射为 0xFFFF。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-deepen-005） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/udp-checksum`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-deepen-005）

```text
PASS 0/5
```

### 修复后输出尾行（D17-deepen-005）

```text
PASS 5/5
```

### 关键代码与 diff 摘要（D17-deepen-005）

```diff
--- before

+++ after

@@ -1,8 +1,17 @@

 def run(src, dst, udp):
+    if len(src) != 4 or len(dst) != 4:
+        raise ValueError("addr")
+    if len(udp) < 8:
+        raise ValueError("udp")
+    udp_len = len(udp)
+    udp = list(udp)
     if len(udp) % 2:
-        udp = list(udp) + [0]
+        udp.append(0)
+    pseudo = list(src) + list(dst) + [0x00, 0x11, (udp_len >> 8) & 0xFF, udp_len & 0xFF]
+    data = pseudo + udp
     s = 0
```

## 失败样例与纠正（D17-deepen-005）

- **误区 1：** 把「首版只对 UDP 报头+载荷求校验和，漏掉 IPv4 伪首部（源/目的 IP、0、协议号 17、UDP…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-deepen-005）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 768 UDP 的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D17-deepen-005）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-deepen-005）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7678 示例：帧长 126 B、CRC16=0xCA9E、RSSI -73 dBm、退避 8 s、输入约 998 token/输出约 598 token（示例单价折算 USD 0.001017） 仅作口径说明，上板需仪器与环境记录（D17-deepen-005）。纠正：首版只对 UDP 报头+载荷求校验和，漏掉 IPv4 伪首部（源/目的 IP、0、协议号 17、UDP 长度），也不处理结果为…（记录 D17-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-deepen-005）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-deepen-005）。

## 放行检查（D17-deepen-005）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-deepen-005）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-deepen-005）
- [ ] diff 仅包含必要改动且可逐行解释（D17-deepen-005）
- [ ] 耗时/token 估算口径与页内字段一致（D17-deepen-005）
- [ ] 明确标注 host-model 非开发板实测（D17-deepen-005）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-deepen-005）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-deepen-005）
- [ ] 已核对 RFC 768 UDP 的适用版本/章节并标注来源（D17-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-deepen-005）

## 关联页面（D17-deepen-005）

- 基础页：[r05-005-ipv4-checksum.md](r05-005-ipv4-checksum.md)
- 同模块关联：[r05-deepen-009-ndef-tlv.md](r05-deepen-009-ndef-tlv.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 来源与核验日期（D17-deepen-005）

以下来源用于「UDP 伪首部校验和主机模型」 口径核对（记录 D17-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-005）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-005）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-005）

---

**上一篇**：[SLIP 帧转义/反转义边界主机模型](./r05-deepen-004-slip-frame-escape.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[2.4GHz Wi-Fi 信道重叠评分主机模型](./r05-deepen-006-wifi-channel-plan.md)
