---
title: "SDK/协议栈版本跟踪——面向LwIP/TCP的操作与验收"
description: "跟踪 ESP-IDF/Zephyr/LwIP/mbedTLS 等版本更新与安全公告；结合 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d20", "维护与误区", "lwip-tcp", "topic/tcp", "topic/network"]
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

# SDK/协议栈版本跟踪——面向LwIP/TCP的操作与验收

「SDK/协议栈版本跟踪——面向LwIP/TCP的操作与验收」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D20-new-008）。本页按 SDK/协议栈版本跟踪组织：验收命令为 `idf.py --version && cat $IDF_PATH/version.txt 2>/dev/null | head`，通过标准为「组件清单/订阅完整」，核验日期 2026-12-16；算例口径种子 1010 示例：帧长 58 B、CRC16=0x1C52、RSSI -60 dBm、退避 1 s、输入约 1330 token/输出约 170 token（示例单价折算 USD 0.000603）。

## 场景锚点与输入事实：SDK/协议栈版本跟踪——面向LwIP…（D20-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D20-new-008 |
| 主题焦点 | 跟踪 ESP-IDF/Zephyr/LwIP/mbedTLS 等版本更新与安全公告；结合 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720… · 记录 D20-new-008 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D20-new-008 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D20-new-008 |
| 主验证命令 | `idf.py --version && cat $IDF_PATH/version.txt 2>/dev/null \| head` · 记录 D20-new-008 |
| 验收指标 | 组件清单/订阅完整 · 记录 D20-new-008 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D20-new-008 |

## 参数、时序与日志速查：SDK/协议栈版本跟踪——面向LwIP…（D20-new-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D20-new-008） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1010 示例：帧长 58 B、CRC16=0x1C52、RSSI -60 dBm、退避 1 s、输入约 1330 token/输出约 170 token（示例单价折算 USD 0.000603） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D20-new-008 的版本、链接与复查周期 |

## 可核验事实（10 条）（D20-new-008）

- **事实 1：** 订阅官方 release notes/security advisories，记录组件/版本/影响。（D20-new-008）
- **事实 2：** 评估是否影响当前项目（TLS、网络栈、Wi-Fi/BLE 驱动、OTA）。（D20-new-008）
- **事实 3：** 升级计划包含回归范围、风险与回滚。（D20-new-008）
- **事实 4：** 文档中的适用版本随升级更新并复查示例。（D20-new-008）
- **事实 5：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D20-new-008）
- **事实 6：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D20-new-008）
- **事实 7：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D20-new-008）
- **事实 8：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D20-new-008）
- **事实 9：** 跟踪 ESP-IDF/Zephyr/LwIP/mbedTLS 等版本更新与安全公告：本页采用 LwIP/TCP 协议栈与 Socket 排错作为落地对象，示例值均标注条件（D20-new-008）
- **事实 10：** 种子 1010 示例：帧长 58 B、CRC16=0x1C52、RSSI -60 dBm、退避 1 s、输入约 1330 token/输出约 170 token（示例单价折算 USD 0.000603）（D20-new-008）

## 适用场景与风险边界：SDK/协议栈版本跟踪——面向LwIP…（D20-new-008）

本页 D20-new-008 的讨论边界限定在 LwIP/TCP 协议栈与 Socket 排错：不做无关 refactor，只围绕 SDK/协议栈版本跟踪收集可验证证据，种子 1010 示例：帧长 58 B、CRC16=0x1C52、RSSI -60 dBm、退避 1 s、输入约 1330 token/输出约 170 token（示例单价折算 USD 0.000603）。（记录 S1010-1675/1） 如果 lwIP 2.1.x 官方文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S1010-1675/2）

工作底稿里应保留这一条：升级计划包含回归范围、风险与回滚。（D20-new-008）（D20-new-008 / S1010-1675）。对 D20-new-008 而言，IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D20-new-008），这是后续判定与回归的依据（S1010-1675）。具体到 D20-new-008：recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D20-new-008）。

针对 SDK/协议栈版本跟踪的落地：LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D20-new-008）；把 D20-new-008 的判定结果写入 S1010-1675。从风险控制角度，种子 1010 示例：帧长 58 B、CRC16=0x1C52、RSSI -60 dBm、退避 1 s、输入约 1330 token/输出约 170 token（示例单价折算 USD 0.000603）（D20-new-008）；在 D20-new-008 中把它写成失败注入或回归用例（S1010-1675）。本页 D20-new-008 的种子算例（S1010-1675）：帧长 58 B、CRC16=0x1C52、RSSI -60 dBm、退避 1 s、输入约 1330 token/输出约 170 token（USD 0.000603）。

风险前置检查：忽略安全公告；同时避免升级不评估依赖兼容。两项都要写成失败注入或回归用例（补充：见「SDK/协议栈版本跟踪——面向LwIP/TCP的操作与验收」）。（记录 S1010-1675/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D20-new-008 记录不得只留结论。（记录 S1010-1675/4）

把以下内容写入 D20-new-008 的复现记录：LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK（S1010-1675）。从风险控制角度，串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入；在 D20-new-008 中把它写成失败注入或回归用例（S1010-1675）。本页证据要求写明：典型故障现象：recv 长期返回 0 或 EAGAIN，并据此记录 S1010-1675。示例值核对行（D20-new-008 / S1010-1675）：58 B、CRC16=0x1C52、-60 dBm、退避 1 s、token 1330/170、费用 USD 0.000603。

D20-new-008 把「SDK/协议栈版本跟踪——面向LwIP/TCP的操作与验收」当作可验证工程：对象 LwIP/TCP 协议栈与 Socket 排错，方法 SDK/协议栈版本跟踪，预算口径种子 1010 示例：帧长 58 B、CRC16=0x1C52、RSSI -60 dBm、退避 1 s、输入约 1330 token/输出约 170 token（示例单价折算 USD 0.000603）。（记录 S1010-1675/5） 本页 S1010-1675 复算样例：0x1C52（CRC16）、58 B 载荷、-60 dBm、1 s、1330/170 token、USD 0.000603，记录于 D20-new-008。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「SDK/协议栈版本跟踪——面向LwIP/TCP的操作与验收」）。（记录 S1010-1675/6）

工作底稿里应保留这一条：日志样例：E (14200) tcp: esp_transport_read: sock=54 select timeout=1000（D20-new-008 / S1010-1675）（补充：见「SDK/协议栈版本跟踪——面向LwIP/TCP的操作与验收」）。在 LwIP/TCP 协议栈与 Socket 排错任务里，日志样例：E (16200) lwip: mem_malloc: could not allocate pbuf，随后用 D20-new-008/S1010-1675 的记录对照预期。工作底稿里应保留这一条：订阅官方 release notes/security advisories，记录组件/版本/影响。（D20-new-008）（D20-new-008 / S1010-1675）。

## 核心操作要点（8 条）（D20-new-008）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py --version && cat $IDF_PATH/version.txt 2>/dev/null | head` 的退出码/摘要，再决定是否修改配置或代码。记录 D20-new-008：对象 LwIP/TCP 协议栈与 Socket 排错，方法 SDK/协议栈版本跟踪，验收命令 `idf.py --version && cat $IDF_PATH/version.txt 2>/dev/null | head`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 lwIP 2.1.x 官方文档，噪声日志先裁剪并保留行号。本页输入标识 sdk-version-watch，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 1010 示例：帧长 58 B、CRC16=0x1C52、RSSI -60 dBm、退避 1 s、输入约 1330 token/输出约 170 token（示例单价折算 USD 0.000603）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 1010 示例：帧长 58 B、CRC16=0x1C52、RSSI -60 dBm、退避 1 s、输入约 1330 token/输出约 170 token（示例单价折算 USD 0.000603） 仅用于说明计算口径。核验口径 D20-new-008：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D20-new-008：先执行 `idf.py --version && cat $IDF_PATH/version.txt 2>/dev/null | head` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖组件清单/订阅完整与异常路径；保留 `idf.py --version && cat $IDF_PATH/version.txt 2>/dev/null | head` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D20-new-008）：组件清单/订阅完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D20-new-008）：忽略安全公告；次级风险升级不评估依赖兼容。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D20-new-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D20-new-008）：下次重跑 `idf.py --version && cat $IDF_PATH/version.txt 2>/dev/null | head`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D20-new-008）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与 SDK/协议栈版本跟踪的路径改写后执行，输出与版本需保存到证据目录（记录 D20-new-008）。

```bash
idf.py --version && cat $IDF_PATH/version.txt 2>/dev/null | head
grep -n 'CONFIG_LWIP\|CONFIG_MBEDTLS' sdkconfig | head -20
git -C $IDF_PATH fetch --tags 2>/dev/null; git -C $IDF_PATH tag | tail -5
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
# 证据保存与校验：种子 1010 示例：帧长 58 B、CRC16=0x1C52、RSSI -60 dBm、退避 1 s、输入约 1330 token/输出约 170 token（示例单价折算 USD 0.000603）
sha256sum evidence_D20-new-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D20-new-008）

```json
{
  "topic": "sdk-version-watch",
  "domain": "lwip-tcp",
  "steps": [
    "建立组件版本清单与订阅源。",
    "每月检查通告并评估影响。"
  ],
  "checks": [
    "组件清单/订阅完整",
    "通告评估记录",
    "升级回归通过"
  ],
  "source": "lwIP 2.1.x 官方文档",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D20-new-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「SDK/协议栈版本跟踪——面向LwIP…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「SDK/协议栈版本跟踪——面向LwIP…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「SDK/协议栈版本跟踪——面向LwIP…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「SDK/协议栈版本跟踪——面向LwIP…」核对：组件清单/订阅完整 | 是否满足「组件清单/订阅完整」 | 命令 `idf.py --version && cat \$IDF_PATH… | 通过 / 需复核（D20-new-008） |
| 检查维度 5 | 「SDK/协议栈版本跟踪——面向LwIP…」核对：通告评估记录 | 是否满足「通告评估记录」 | 命令 `idf.py --version && cat \$IDF_PATH… | 通过 / 需复核（D20-new-008） |

## 预算、重试与时间口径（D20-new-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1330 token / 输出约 170 token | 按示例单价折算 USD 0.000603；种子 1010 示例：帧长 58 B、CRC16=0x1C52、RSSI -60 dBm、退避 1 s、输入约 1330 token/输出约 170 token（示例单价折算 USD 0.000603） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -60 dBm，帧长 58 B，CRC16=0x1C52 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D20-new-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D20-new-008）

- **误区 1：** 把「忽略安全公告」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D20-new-008）。纠正：升级不评估依赖兼容（记录 D20-new-008）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D20-new-008）。纠正：文档版本滞后（记录 D20-new-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖升级不评估依赖兼容，必须保留失败输出与 diff（D20-new-008）。纠正：无升级回归基线（记录 D20-new-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1010 示例：帧长 58 B、CRC16=0x1C52、RSSI -60 dBm、退避 1 s、输入约 1330 token/输出约 170 token（示例单价折算 USD 0.000603） 仅作口径说明，上板需仪器与环境记录（D20-new-008）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D20-new-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D20-new-008）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D20-new-008）。

## 放行检查（D20-new-008）

- [ ] 组件清单/订阅完整（D20-new-008）
- [ ] 通告评估记录（D20-new-008）
- [ ] 升级回归通过（D20-new-008）
- [ ] 文档版本更新（D20-new-008）
- [ ] 10% 丢包下重连/重试成功（D20-new-008）
- [ ] 任意分片下协议解析 100% 通过（D20-new-008）
- [ ] 已保存 `idf.py --version && cat $IDF_PATH/version.txt 2>/dev/null | head` 的原始输出、退出码与版本/日期…（D20-new-008）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D20-new-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D20-new-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D20-new-008）

## 相关条目（D20-new-008）

- 配套深化页：[r05-deepen-008-sdk-version-watch-routing-context.md](r05-deepen-008-sdk-version-watch-routing-context.md)
- 同模块关联：[r05-002-tool-version-change.md](r05-002-tool-version-change.md)
- 跨模块阅读 D03：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)

## 来源与口径核对（D20-new-008）

以下来源用于「SDK/协议栈版本跟踪——面向LwIP/TCP的操作与验收」 口径核对（记录 D20-new-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-008）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-008）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-008）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-008）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-008）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-new-008）

---

**上一篇**：[MQTT 3.1.1/5 over TLS 联网与重连场景下的抓包/调试工具升级](./r05-007-capture-tool-upgrade.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：文档复查节奏与责任人（OTA 升级）](./r05-009-doc-revision-cadence.md)
