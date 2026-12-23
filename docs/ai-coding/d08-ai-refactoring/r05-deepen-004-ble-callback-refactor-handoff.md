---
title: "深化：专题：BLE 回调与事件驱动重构（LwIP/TCP）——团队交接与知识沉淀"
description: "团队交接与知识沉淀：围绕「 专题：BLE 回调与事件驱动重构（LwIP/TCP）」补充 LwIP/TCP 协议栈与 Socket 排错场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d08-ai-refactoring/r05-004-ble-callback-refactor.md"
sources:
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：BLE 回调与事件驱动重构（LwIP/TCP）——团队交接与知识沉淀

「深化：专题：BLE 回调与事件驱动重构（LwIP/TCP）——团队交接与知识沉淀」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D08-deepen-004）。本页按团队交接与知识沉淀组织：验收命令为 `btmon -w ble.btsnoop`，通过标准为「回调最坏执行 <1 ms」，核验日期 2026-12-16；算例口径种子 8473 示例：帧长 81 B、CRC16=0xB349、RSSI -43 dBm、退避 8 s、输入约 393 token/输出约 433 token（示例单价折算 USD 0.000637）。

## 事实与参数锚点：深化：专题：BLE…（D08-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D08-deepen-004 |
| 主题焦点 | 团队交接与知识沉淀：围绕「 专题：BLE 回调与事件驱动重构（LwIP/TCP）」补充 LwIP/TCP 协议栈与 Socket 排错场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D08-deepen-004 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D08-deepen-004 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D08-deepen-004 |
| 主验证命令 | `btmon -w ble.btsnoop` · 记录 D08-deepen-004 |
| 验收指标 | 回调最坏执行 <1 ms · 记录 D08-deepen-004 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D08-deepen-004 |

## 寄存器与命令速查：深化：专题：BLE 回调与事件驱动重…（D08-deepen-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D08-deepen-004） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8473 示例：帧长 81 B、CRC16=0xB349、RSSI -43 dBm、退避 8 s、输入约 393 token/输出约 433 token（示例单价折算 USD 0.000637） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D08-deepen-004 的版本、链接与复查周期 |

## 可核验事实清单（D08-deepen-004）

- **事实 1：** 回调只拷贝数据/句柄并入队，不执行 flash 写、网络请求或长计算。（D08-deepen-004）
- **事实 2：** 通知/写事件按连接代次（conn_handle）标记，断开后丢弃旧事件。（D08-deepen-004）
- **事实 3：** 集中定义事件枚举与状态机，减少散落的全局标志。（D08-deepen-004）
- **事实 4：** 对高频 notify 做合并/限流，避免队列溢出与内存增长。（D08-deepen-004）
- **事实 5：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D08-deepen-004）
- **事实 6：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D08-deepen-004）
- **事实 7：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D08-deepen-004）
- **事实 8：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D08-deepen-004）
- **事实 9：** 把 BLE 回调里的业务逻辑剥离到事件队列，降低阻塞与竞态：本页采用 LwIP/TCP 协议栈与 Socket 排错作为落地对象，示例值均标注条件（D08-deepen-004）
- **事实 10：** 种子 8473 示例：帧长 81 B、CRC16=0xB349、RSSI -43 dBm、退避 8 s、输入约 393 token/输出约 433 token（示例单价折算 USD 0.000637）（D08-deepen-004）

## 场景说明与限制条件：深化：专题：BLE…（D08-deepen-004）

「深化：专题：BLE 回调与事件驱动重构（LwIP/TCP）——团队交接与知识沉淀」是 D08-deepen-004 的核心记录：对象 LwIP/TCP 协议栈与 Socket 排错，方法团队交接与知识沉淀，所有数值均标注来源/测试条件，种子 8473 示例：帧长 81 B、CRC16=0xB349、RSSI -43 dBm、退避 8 s、输入约 393 token/输出约 433 token（示例单价折算 USD 0.000637）。（记录 S8473-6914/1） 执行顺序采用单变量：先记录基线 `btmon -w ble.btsnoop`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S8473-6914/2）

现场记录要点：定义事件结构体与队列，回调只投递；填写时附上 D08-deepen-004 与编号 S8473-6914。现场核对项（D08-deepen-004）：回调只拷贝数据/句柄并入队，不执行 flash 写、网络请求或长计算（补充：见「深化：专题：BLE 回调与事件驱动重构（LwIP/TCP）——团队交接与知识沉淀」）。（D08-deepen-004），同时保留 S8473-6914 的原始输出。在 D08-deepen-004 的证据表中补一行：集中定义事件枚举与状态机，减少散落的全局标志。（D08-deepen-004）（编号 S8473-6914）。

在执行记录中补充：对高频 notify 做合并/限流，避免队列溢出与内存增长。（D08-deepen-004），并由 D08-deepen-004 的验收清单核对（S8473-6914）。针对团队交接与知识沉淀的落地：TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D08-deepen-004）；把 D08-deepen-004 的判定结果写入 S8473-6914。对 D08-deepen-004 的预算口径（S8473-6914）：输入 393 token、输出 433 token、折算 USD 0.000637；伴随 0xB349/81 B/-43 dBm/8 s 的复算参数。

团队复用时把本页的检查清单和模板放入 LwIP/TCP 协议栈与 Socket 排错的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「深化：专题：BLE 回调与事件驱动重构（LwIP/TCP）——团队交接与知识沉淀」）。（记录 S8473-6914/3） 记录 D08-deepen-004 的下一步：按 `btmon -w ble.btsnoop` 复跑并保存输出；若仍失败，把事件队列满丢包无告警写成最小反例。（记录 S8473-6914/4）

围绕 D08-deepen-004，LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D08-deepen-004）；该条对应记录编号 S8473-6914。把上述事实落到 LwIP/TCP 协议栈与 Socket 排错场景：种子 8473 示例：帧长 81 B、CRC16=0xB349、RSSI -43 dBm、退避 8 s、输入约 393 token/输出约 433 token（示例单价折算 USD 0.000637）（D08-deepen-004），最终以 `btmon -w ble.btsnoop` 输出复核（D08-deepen-004 / S8473-6914）。对 D08-deepen-004 而言，LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK，这是后续判定与回归的依据（S8473-6914）。记录 D08-deepen-004/S8473-6914 的示例参数：81 B 帧、0xB349 校验、-43 dBm、8 s 退避、393/433 token（USD 0.000637）。

「深化：专题：BLE 回调与事件驱动重构（LwIP/TCP）——团队交接与知识沉淀」（D08-deepen-004）不假设读者记住手册细节，先把 LwIP/TCP 协议栈与 Socket 排错的寄存器/协议字段与团队交接与知识沉淀的观测点放到同一证据目录。（记录 S8473-6914/5） 本页 D08-deepen-004 的种子算例（S8473-6914）：帧长 81 B、CRC16=0xB349、RSSI -43 dBm、退避 8 s、输入约 393 token/输出约 433 token（USD 0.000637）。本页算例/预算口径：种子 8473 示例：帧长 81 B、CRC16=0xB349、RSSI -43 dBm、退避 8 s、输入约 393 token/输出约 433 token（示例单价折算 USD 0.000637）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S8473-6914/6）

工作底稿里应保留这一条：串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入（D08-deepen-004 / S8473-6914）（补充：见「深化：专题：BLE 回调与事件驱动重构（LwIP/TCP）——团队交接与知识沉淀」）。结合团队交接与知识沉淀，典型故障现象：recv 长期返回 0 或 EAGAIN；若与预期不符，按 S8473-6914 回到原始证据定位（D08-deepen-004）。记录 D08-deepen-004 的关键前提：日志样例：E (14200) tcp: esp_transport_read: sock=54 select timeout=1000；对应 S8473-6914 的证据文件。

## 关键结论与口径（8 条）（D08-deepen-004）

1. **范围与完成定义。** 处理「深化：专题：BLE 回调与事件驱动重构（LwIP/TCP）——团队交接与知识沉淀」时先固定完成定义：以 `btmon -w ble.btsnoop` 复跑并满足「回调最坏执行 <1 ms」，改动范围限定在 LwIP/TCP 协议栈与 Socket 排错，不顺手修改无关模块。记录 D08-deepen-004：对象 LwIP/TCP 协议栈与 Socket 排错，方法团队交接与知识沉淀，验收命令 `btmon -w ble.btsnoop`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 ble-callback-refactor-handoff，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 8473 示例：帧长 81 B、CRC16=0xB349、RSSI -43 dBm、退避 8 s、输入约 393 token/输出约 433 token（示例单价折算 USD 0.000637）。
3. **事实参数与口径。** 引用官方来源 lwIP 2.1.x 官方文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D08-deepen-004：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D08-deepen-004：先执行 `btmon -w ble.btsnoop` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖回调最坏执行 <1 ms 与异常路径；保留 `btmon -w ble.btsnoop` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D08-deepen-004）：回调最坏执行 <1 ms；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D08-deepen-004）：事件队列满丢包无告警；次级风险旧连接事件污染新连接。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D08-deepen-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `btmon -w ble.btsnoop` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D08-deepen-004）：下次重跑 `btmon -w ble.btsnoop`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D08-deepen-004）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与团队交接与知识沉淀的路径改写后执行，输出与版本需保存到证据目录（记录 D08-deepen-004）（补充：见「深化：专题：BLE 回调与事件驱动重构（LwIP/TCP）——团队交接与知识沉淀」）。

```bash
btmon -w ble.btsnoop
west build -b nrf52840dk_nrf52840 && west flash
idf.py -p /dev/ttyUSB0 monitor
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
# 证据保存与校验：种子 8473 示例：帧长 81 B、CRC16=0xB349、RSSI -43 dBm、退避 8 s、输入约 393 token/输出约 433 token（示例单价折算 USD 0.000637）
sha256sum evidence_D08-deepen-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D08-deepen-004）

```json
{
  "topic": "ble-callback-refactor",
  "domain": "lwip-tcp",
  "steps": [
    "梳理回调里的阻塞/重入点。",
    "定义事件结构体与队列，回调只投递。"
  ],
  "checks": [
    "回调最坏执行 <1 ms",
    "高频事件无丢包/有序",
    "断开重连 100 次无泄漏"
  ],
  "source": "lwIP 2.1.x 官方文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D08-deepen-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：专题：BLE 回调与事件驱动重构…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「深化：专题：BLE 回调与事件驱动重构…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「深化：专题：BLE 回调与事件驱动重构…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「深化：专题：BLE 回调与事件驱动重构…」核对：回调最坏执行 <1 ms | 是否满足「回调最坏执行 <1 ms」 | 命令 `btmon -w ble.btsnoop` 输出/日志 | 通过 / 需复核（D08-deepen-004） |
| 检查维度 5 | 「深化：专题：BLE 回调与事件驱动重构…」核对：高频事件无丢包/有序 | 是否满足「高频事件无丢包/有序」 | 命令 `btmon -w ble.btsnoop` 输出/日志 | 通过 / 需复核（D08-deepen-004） |

## 预算、重试与时间口径（D08-deepen-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 393 token / 输出约 433 token | 按示例单价折算 USD 0.000637；种子 8473 示例：帧长 81 B、CRC16=0xB349、RSSI -43 dBm、退避 8 s、输入约 393 token/输出约 433 token（示例单价折算 USD 0.000637） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -43 dBm，帧长 81 B，CRC16=0xB349 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D08-deepen-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D08-deepen-004）

- **误区 1：** 把「事件队列满丢包无告警」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D08-deepen-004）。纠正：旧连接事件污染新连接（记录 D08-deepen-004）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D08-deepen-004）。纠正：回调栈溢出（记录 D08-deepen-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖旧连接事件污染新连接，必须保留失败输出与 diff（D08-deepen-004）。纠正：全局状态多任务竞争（记录 D08-deepen-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8473 示例：帧长 81 B、CRC16=0xB349、RSSI -43 dBm、退避 8 s、输入约 393 token/输出约 433 token（示例单价折算 USD 0.000637） 仅作口径说明，上板需仪器与环境记录（D08-deepen-004）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D08-deepen-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D08-deepen-004）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D08-deepen-004）。

## 放行检查（D08-deepen-004）

- [ ] 回调最坏执行 <1 ms（D08-deepen-004）
- [ ] 高频事件无丢包/有序（D08-deepen-004）
- [ ] 断开重连 100 次无泄漏（D08-deepen-004）
- [ ] 状态机单测覆盖（D08-deepen-004）
- [ ] 10% 丢包下重连/重试成功（D08-deepen-004）
- [ ] 任意分片下协议解析 100% 通过（D08-deepen-004）
- [ ] 已保存 `btmon -w ble.btsnoop` 的原始输出、退出码与版本/日期（2026-12-16）（D08-deepen-004）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D08-deepen-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D08-deepen-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D08-deepen-004）

## 相关条目（D08-deepen-004）

- 基础页：[r05-004-ble-callback-refactor.md](r05-004-ble-callback-refactor.md)
- 同模块关联：[r05-deepen-003-mqtt-lib-swap-automation.md](r05-deepen-003-mqtt-lib-swap-automation.md)
- 跨模块阅读 D11：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)

## 来源与核验日期（D08-deepen-004）

以下来源用于「深化：专题：BLE 回调与事件驱动重构（LwIP/TCP…」 口径核对（记录 D08-deepen-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-004）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-004）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-004）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-004）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-004）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-004）

---

**上一篇**：[MQTT 客户端库替换与兼容层——面向MQTT/TLS的操作与验收——自动化脚本与批处理](./r05-deepen-003-mqtt-lib-swap-automation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OTA 升级项目阻塞轮询改造为事件循环指南——网络出口、代理与离线回退](./r05-deepen-005-sync-to-event-loop-egress-offline.md)
