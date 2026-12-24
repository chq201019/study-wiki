---
title: "IPv6 地址 RFC 5952 规范化压缩主机模型"
description: "主机模型实测案例 ipv6-compress：TCP/IP / IPv6 地址表示；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "ipv6-compress · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "ipv6-compress"
sources:
  - "RFC 5952 IPv6 地址文本表示 · https://www.rfc-editor.org/rfc/rfc5952.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 4291 IPv6 编址 · https://www.rfc-editor.org/rfc/rfc4291.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# IPv6 地址 RFC 5952 规范化压缩主机模型

「IPv6 地址 RFC 5952 规范化压缩主机模型」不假设读者已记住手册细节，因此把对象「ipv6-compress 主机模型实验（LwIP/TCP 协议栈与 Socket 排错）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-new-013）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 8441 示例：帧长 49 B、CRC16=0x7D29、RSSI -66 dBm、退避 2 s、输入约 361 token/输出约 401 token（示例单价折算 USD 0.000589）。

## 场景事实卡：IPv6 地址 RFC 5952…（D17-new-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ipv6-compress 主机模型实验（LwIP/TCP 协议栈与 Socket 排错） · 记录 D17-new-013 |
| 主题焦点 | 主机模型实测案例 ipv6-compress：TCP/IP / IPv6 地址表示；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-013 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D17-new-013 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D17-new-013 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-013 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-new-013 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D17-new-013 |

## 故障现象与参数对照：IPv6 地址 RFC 5952…（D17-new-013）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D17-new-013） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8441 示例：帧长 49 B、CRC16=0x7D29、RSSI -66 dBm、退避 2 s、输入约 361 token/输出约 401 token（示例单价折算 USD 0.000589） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-new-013 的版本、链接与复查周期 |

## 10 条具体事实（D17-new-013）

- **事实 1：** 实测对象：ipv6-compress「IPv6 地址 RFC 5952 规范化压缩主机模型」，领域 TCP/IP / IPv6 地址表示，记录 D17-new-013
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `ipv6-compress` 目录运行
- **事实 4：** diff 事实：+27/-7 行（hunks=3），涉及源码/测试共 54 行
- **事实 5：** 测试事实：修复前 2/9（rc=1），修复后 9/9（rc=0），尾行 PASS 9/9
- **事实 6：** 耗时事实：修复前 36.04 ms，修复后 68.33 ms，合计 104.37 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 95 token、输出估算 237 token，折算 USD 0.000313（示例单价口径）
- **事实 8：** 缺陷与修复：首版遇到第一个 0 组就压缩（即使只有一个 0），且不取最长零串、不做小写与前导零处理，输出不符合 RFC 5952。修复：解析 8 组 16 位整数：小写去前导零；找长度 ≥2 的最长连续零串（并列取最前）替换为 ::；无则正常拼接；非法输入抛 ValueError。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-013）
- **事实 10：** 来源与复现：RFC 5952 IPv6 地址文本表示等 2 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/ipv6-compress`，核验日期 2026-12-16（记录 D17-new-013）

## 场景拆解与工程边界：IPv6 地址 RFC 5952…（D17-new-013）

页面 D17-new-013 以 ipv6-compress 主机模型实验（LwIP/TCP 协议栈与 Socket 排错） 为中心，不做范围外改动；主线网络调试证据链，种子 8441 示例：帧长 49 B、CRC16=0x7D29、RSSI -66 dBm、退避 2 s、输入约 361 token/输出约 401 token（示例单价折算 USD 0.000589）。（记录 S8441-5545/1） 操作时先读 RFC 5952 IPv6 地址文本表示的版本与章节，再对照本地 `python3 test_impl.py` 输出；若结果不符，回到 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 检查配置差异。（记录 S8441-5545/2）

在 D17-new-013 的证据表中补一行：来源与复现：RFC 5952 IPv6 地址文本表示等 2 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/ipv6-compress`，核验日期 2026-12-16（记录 D17-new-013）（编号 S8441-5545）。对 D17-new-013 的验收而言，LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK；核对通过后登记 S8441-5545。具体到 D17-new-013：串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入。

面向 LwIP/TCP 协议栈与 Socket 排错的交叉验证：典型故障现象：connect 返回 -1 errno=11/ECONNREFUSED，与 S8441-5545 对应的日志/抓包时间窗一并归档（D17-new-013）。结合网络调试证据链，典型故障现象：大包发送卡住/半包解析错；若与预期不符，按 S8441-5545 回到原始证据定位（D17-new-013）。记录 D17-new-013/S8441-5545 的示例参数：49 B 帧、0x7D29 校验、-66 dBm、2 s 退避、361/401 token（USD 0.000589）。

若日志或抓包与预期不符，先复核 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 与版本信息，再调整假设（D17-new-013）（补充：见「IPv6 地址 RFC 5952 规范化压缩主机模型」）。（记录 S8441-5545/3） 完成后把本页 D17-new-013 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S8441-5545/4）

现场核对项（D17-new-013）：日志样例：W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3，同时保留 S8441-5545 的原始输出。面向 LwIP/TCP 协议栈与 Socket 排错的交叉验证：首版遇到第一个 0 组就压缩（即使只有一个 0），且不取最长零串、不做小写与前导零处理，输出不符合 RFC 5952，与 S8441-5545 对应的日志/抓包时间窗一并归档（D17-new-013）。在 D17-new-013 的核查（编号 S8441-5545）中，只保留成功日志而丢失失败与修复证据。本页 D17-new-013 的种子算例（S8441-5545）：帧长 49 B、CRC16=0x7D29、RSSI -66 dBm、退避 2 s、输入约 361 token/输出约 401 token（USD 0.000589）。

本页 D17-new-013 处理「IPv6 地址 RFC 5952 规范化压缩主机模型」，对象锁定为 ipv6-compress 主机模型实验（LwIP/TCP 协议栈与 Socket 排错），方法以网络调试证据链为主线，先固定种子 8441 示例：帧长 49 B、CRC16=0x7D29、RSSI -66 dBm、退避 2 s、输入约 361 token/输出约 401 token（示例单价折算 USD 0.000589）。（记录 S8441-5545/5） 对 D17-new-013 的预算口径（S8441-5545）：输入 361 token、输出 401 token、折算 USD 0.000589；伴随 0x7D29/49 B/-66 dBm/2 s 的复算参数。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 LwIP/TCP 协议栈与 Socket 排错故障先读本页清单避免重复踩坑（补充：见「IPv6 地址 RFC 5952 规范化压缩主机模型」）。（记录 S8441-5545/6）

将修复前测试确实失败（rc≠0）且原因与缺陷描述一致列为 D17-new-013 的必填证据（编号 S8441-5545）。在 LwIP/TCP 协议栈与 Socket 排错任务里，diff 仅包含必要改动且可逐行解释，随后用 D17-new-013/S8441-5545 的记录对照预期。记录 D17-new-013 的关键前提：保存修复前失败输出与基线耗时；对应 S8441-5545 的证据文件。

## 方法要点（8 条）（D17-new-013）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 test_impl.py` 的退出码/摘要，再决定是否修改配置或代码。记录 D17-new-013：对象 ipv6-compress 主机模型实验（LwIP/TCP 协议栈与 Socket 排错），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 ipv6-compress，来源锚点 RFC 5952 IPv6 地址文本表示，算例/预算种子 8441 示例：帧长 49 B、CRC16=0x7D29、RSSI -66 dBm、退避 2 s、输入约 361 token/输出约 401 token（示例单价折算 USD 0.000589）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8441 示例：帧长 49 B、CRC16=0x7D29、RSSI -66 dBm、退避 2 s、输入约 361 token/输出约 401 token（示例单价折算 USD 0.000589） 仅用于说明计算口径。核验口径 D17-new-013：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D17-new-013：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D17-new-013）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D17-new-013）：首版遇到第一个 0 组就压缩（即使只有一个 0），且不取最长零串、不做小写与前导零处理，输出不符合 RFC 5952…；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D17-new-013）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 test_impl.py` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D17-new-013）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-new-013）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | IPv6 地址 RFC 5952 规范化压缩主机模型；领域 TCP/IP / IPv6 地址表示；记录 D17-new-013 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 27 行、删除 7 行（hunks=3）；涉及源码/测试合计 54 行 |
| 测试结果 | 修复前 2/9 通过（rc=1）；修复后 9/9 通过（rc=0）；尾行 `PASS 9/9` |
| 耗时（墙钟） | 修复前 36.04 ms；修复后 68.33 ms；合计 104.37 ms（本机实测） |
| Token/费用口径 | 输入估算 95 token、输出估算 237 token，按示例单价折算 USD 0.000313；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版遇到第一个 0 组就压缩（即使只有一个 0），且不取最长零串、不做小写与前导零处理，输出不符合 RFC 5952。修复：解析 8 组 16 位整数：小写去前导零；找长度 ≥2 的最长连续零串（并列取最前）替换为 ::；无则正常拼接；非法输入抛 ValueError。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-new-013） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/ipv6-compress`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-new-013）

```text
PASS 2/9
```

### 修复后输出尾行（D17-new-013）

```text
PASS 9/9
```

### 关键代码与 diff 摘要（D17-new-013）

```diff
--- before

+++ after

@@ -4,10 +4,30 @@

         raise ValueError("groups")
-    out = []
-    done = False
+    vals = []
     for p in parts:
-        if p == "0" and not done:
-            out.append("")
-            done = True
+        if not p or len(p) > 4:
+            raise ValueError("group")
+        try:
+            v = int(p, 16)
+        except ValueError:
```

## 误区与纠正（D17-new-013）

- **误区 1：** 把「首版遇到第一个 0 组就压缩（即使只有一个 0），且不取最长零串、不做小写与前导零处理，输出不符合…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-new-013）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-013）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 5952 IPv6 地址文本表示的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D17-new-013）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-new-013）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-new-013）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-new-013）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8441 示例：帧长 49 B、CRC16=0x7D29、RSSI -66 dBm、退避 2 s、输入约 361 token/输出约 401 token（示例单价折算 USD 0.000589） 仅作口径说明，上板需仪器与环境记录（D17-new-013）。纠正：首版遇到第一个 0 组就压缩（即使只有一个 0），且不取最长零串、不做小写与前导零处理，输出不符合 RFC 5952。（记录 D17-new-013）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-new-013）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-013）。

## 验收核对表（D17-new-013）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-new-013）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-new-013）
- [ ] diff 仅包含必要改动且可逐行解释（D17-new-013）
- [ ] 耗时/token 估算口径与页内字段一致（D17-new-013）
- [ ] 明确标注 host-model 非开发板实测（D17-new-013）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-new-013）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-new-013）
- [ ] 已核对 RFC 5952 IPv6 地址文本表示的适用版本/章节并标注来源（D17-new-013）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-new-013）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-new-013）

## 参考与互链（D17-new-013）

- 同模块关联：[r05-011-tls-cert-days.md](r05-011-tls-cert-days.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 引用来源与核验（D17-new-013）

以下来源用于「IPv6 地址 RFC 5952 规范化压缩主机模型」 口径核对（记录 D17-new-013），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 5952 IPv6 地址文本表示：[https://www.rfc-editor.org/rfc/rfc5952.html](https://www.rfc-editor.org/rfc/rfc5952.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-013）
- RFC 4291 IPv6 编址：[https://www.rfc-editor.org/rfc/rfc4291.html](https://www.rfc-editor.org/rfc/rfc4291.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-013）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-013）

---

**上一篇**：[ESP-AT 响应/URC/错误码解析主机模型](./r05-012-at-response.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT 主题过滤器匹配与 \$SYS 边界主机模型](./r05-deepen-001-mqtt-topic-match.md)
