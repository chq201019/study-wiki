---
title: " 专题：LoRaWAN 节点固件实现（CoAP/Thread）"
description: "集成 SX1262/SX1276 驱动与 LoRaWAN 协议栈（OTAA/上报/下行/低功耗）；结合 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11、Content-Format=12、Uri-Query=15、Block2=23、Block1=27；802.15.4 信道 11–26"
sources:
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread CLI 参考 · https://openthread.io/reference/cli/index · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread Thread 入门 · https://openthread.io/guides/thread-primer · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CSA Matter 概览 · https://csa-iot.org/all-solutions/matter/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：LoRaWAN 节点固件实现（CoAP/Thread）

「 专题：LoRaWAN 节点固件实现（CoAP/Thread）」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D15-new-009）。本页按 LoRaWAN 节点固件实现组织：验收命令为 `tcpdump -i any -nn 'udp port 1700' -w lorawan.pcap`，通过标准为「OTAA 3 次内入网」，核验日期 2026-12-16；算例口径种子 6035 示例：帧长 43 B、CRC16=0xC7A3、RSSI -80 dBm、退避 1 s、输入约 755 token/输出约 395 token（示例单价折算 USD 0.0007）。

## 场景锚点与输入事实：专题：LoRaWAN…（D15-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D15-new-009 |
| 主题焦点 | 集成 SX1262/SX1276 驱动与 LoRaWAN 协议栈（OTAA/上报/下行/低功耗）；结合 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4… · 记录 D15-new-009 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D15-new-009 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D15-new-009 |
| 主验证命令 | `tcpdump -i any -nn 'udp port 1700' -w lorawan.pcap` · 记录 D15-new-009 |
| 验收指标 | OTAA 3 次内入网 · 记录 D15-new-009 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D15-new-009 |

## 现场速查卡：专题：LoRaWAN 节点固件实现…（D15-new-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D15-new-009） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6035 示例：帧长 43 B、CRC16=0xC7A3、RSSI -80 dBm、退避 1 s、输入约 755 token/输出约 395 token（示例单价折算 USD 0.0007） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D15-new-009 的版本、链接与复查周期 |

## 本页事实清单（D15-new-009）

- **事实 1：** 初始化 SPI、复位、DIO 中断与射频参数（频点/带宽/SF/功率/同步字）。（D15-new-009）
- **事实 2：** OTAA 入网保存 DevAddr/会话密钥，处理 JoinAccept 在 RX1/RX2 窗口接收。（D15-new-009）
- **事实 3：** 上报间隔按占空比约束，Class A 下行只在 TX 后窗口接收。（D15-new-009）
- **事实 4：** SPI 读写寄存器回读确认、入网失败退避与日志脱敏（AppKey 不打印）。（D15-new-009）
- **事实 5：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D15-new-009）
- **事实 6：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D15-new-009）
- **事实 7：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D15-new-009）
- **事实 8：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D15-new-009）
- **事实 9：** 集成 SX1262/SX1276 驱动与 LoRaWAN 协议栈（OTAA/上报/下行/低功耗）：本页采用 CoAP 与 Thread/Matter 入网作为落地对象，示例值均标注条件（D15-new-009）
- **事实 10：** 种子 6035 示例：帧长 43 B、CRC16=0xC7A3、RSSI -80 dBm、退避 1 s、输入约 755 token/输出约 395 token（示例单价折算 USD 0.0007）（D15-new-009）

## 工程场景与边界条件：专题：LoRaWAN…（D15-new-009）

页面 D15-new-009 面向需要交付结果的读者：核心是 CoAP 与 Thread/Matter 入网的 LoRaWAN 节点固件实现，参数按 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… 核对，种子 6035 示例：帧长 43 B、CRC16=0xC7A3、RSSI -80 dBm、退避 1 s、输入约 755 token/输出约 395 token（示例单价折算 USD 0.0007）。（记录 S6035-7447/1） 团队复用时把本页的检查清单和模板放入 CoAP 与 Thread/Matter 入网的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S6035-7447/2）

复核清单第 D15-new-009 项：典型故障现象：ot-ctl state 一直是 detached（编号 S6035-7447）。记录 D15-new-009 的关键前提：典型故障现象：节点加入后 1 min 内掉线；对应 S6035-7447 的证据文件。本页证据要求写明：日志样例：I (5001) ot: radio: channel=15 panid=0x1a2b，并据此记录 S6035-7447。

执行 LoRaWAN 节点固件实现时注意：日志样例：W (8000) coap: retransmission #4 timeout；最终由 D15-new-009 的清单核验（S6035-7447）。面向 CoAP 与 Thread/Matter 入网，AppKey 字节序或日志泄露；若偏差超阈值，按 D15-new-009 的步骤回退（S6035-7447）。编号 S6035-7447（D15-new-009）的算例条件：CRC16=0xC7A3，帧长 43 B，信号 -80 dBm，重试退避 1 s，预算 755+395 token（USD 0.0007）。

团队复用时把本页的检查清单和模板放入 CoAP 与 Thread/Matter 入网的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「 专题：LoRaWAN 节点固件实现（CoAP/Thread）」）。（记录 S6035-7447/3） 最终交付包含：证据包、命令记录、种子 6035 示例：帧长 43 B、CRC16=0xC7A3、RSSI -80 dBm、退避 1 s、输入约 755 token/输出约 395 token（示例单价折算 USD 0.0007） 的预算说明、风险清单与验收签字。（记录 S6035-7447/4）

复核清单第 D15-new-009 项：连续 100 帧丢包 <2%（编号 S6035-7447）。从风险控制角度，实现 OTAA join 与 join 状态机；在 D15-new-009 中把它写成失败注入或回归用例（S6035-7447）。对 D15-new-009 而言，初始化 SPI、复位、DIO 中断与射频参数（频点/带宽/SF/功率/同步字）。（D15-new-009），这是后续判定与回归的依据（S6035-7447）。本页 D15-new-009 的种子算例（S6035-7447）：帧长 43 B、CRC16=0xC7A3、RSSI -80 dBm、退避 1 s、输入约 755 token/输出约 395 token（USD 0.0007）。

「 专题：LoRaWAN 节点固件实现（CoAP/Thread）」（D15-new-009）不假设读者记住手册细节，先把 CoAP 与 Thread/Matter 入网的寄存器/协议字段与 LoRaWAN 节点固件实现的观测点放到同一证据目录。（记录 S6035-7447/5） 本页 D15-new-009 的种子算例（S6035-7447）：帧长 43 B、CRC16=0xC7A3、RSSI -80 dBm、退避 1 s、输入约 755 token/输出约 395 token（USD 0.0007）。遗留项须写清影响范围、临时绕过方式与到期复查日；D15-new-009 记录不得只留结论。（记录 S6035-7447/6）

在 D15-new-009 的核查（编号 S6035-7447）中，上报间隔按占空比约束，Class A 下行只在 TX 后窗口接收。（D15-new-009）。从 CoAP 与 Thread/Matter 入网的观测点出发，CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D15-new-009）；D15-new-009 的复跑结果记入 S6035-7447。将 CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D15-new-009） 列为 D15-new-009 的必填证据（编号 S6035-7447）。

## 关键要点（8 条）（D15-new-009）

1. **范围与完成定义。** 处理「 专题：LoRaWAN 节点固件实现（CoAP/Thread）」时先固定完成定义：以 `tcpdump -i any -nn 'udp port 1700' -w lorawan.pcap` 复跑并满足「OTAA 3 次内入网」，改动范围限定在 CoAP 与 Thread/Matter 入网，不顺手修改无关模块。记录 D15-new-009：对象 CoAP 与 Thread/Matter 入网，方法 LoRaWAN 节点固件实现，验收命令 `tcpdump -i any -nn 'udp port 1700' -w lorawan.pcap`。
2. **输入证据与上下文。** 把 RFC 7252 CoAP 的适用版本、章节与本地 `tcpdump -i any -nn 'udp port 1700' -w lorawan.pcap` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 fw-lorawan-node，来源锚点 RFC 7252 CoAP，算例/预算种子 6035 示例：帧长 43 B、CRC16=0xC7A3、RSSI -80 dBm、退避 1 s、输入约 755 token/输出约 395 token（示例单价折算 USD 0.0007）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 6035 示例：帧长 43 B、CRC16=0xC7A3、RSSI -80 dBm、退避 1 s、输入约 755 token/输出约 395 token（示例单价折算 USD 0.0007） 仅用于说明计算口径。核验口径 D15-new-009：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D15-new-009：先执行 `tcpdump -i any -nn 'udp port 1700' -w lorawan.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 OTAA 3 次内入网与异常路径；保留 `tcpdump -i any -nn 'udp port 1700' -w lorawan.pcap` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D15-new-009）：OTAA 3 次内入网；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D15-new-009）：频点/同步字/功率不匹配；次级风险 AppKey 字节序或日志泄露。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 6035 示例：帧长 43 B、CRC16=0xC7A3、RSSI -80 dBm、退避 1 s、输入约 755 token/输出约 395 token（示例单价折算 USD 0.0007） 记录。边界记录（D15-new-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D15-new-009）：下次重跑 `tcpdump -i any -nn 'udp port 1700' -w lorawan.pcap`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D15-new-009）

以下命令按 CoAP 与 Thread/Matter 入网与 LoRaWAN 节点固件实现的路径改写后执行，输出与版本需保存到证据目录（记录 D15-new-009）。

```bash
tcpdump -i any -nn 'udp port 1700' -w lorawan.pcap
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
idf.py -p /dev/ttyUSB0 monitor
ot-ctl state
ot-ctl dataset active -x
# 证据保存与校验：种子 6035 示例：帧长 43 B、CRC16=0xC7A3、RSSI -80 dBm、退避 1 s、输入约 755 token/输出约 395 token（示例单价折算 USD 0.0007）
sha256sum evidence_D15-new-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D15-new-009）

```json
{
  "topic": "fw-lorawan-node",
  "domain": "coap-thread",
  "steps": [
    "SPI 读 RegOpMode 确认 LoRa 模式。",
    "实现 OTAA join 与 join 状态机。"
  ],
  "checks": [
    "OTAA 3 次内入网",
    "连续 100 帧丢包 <2%",
    "占空比合规"
  ],
  "source": "RFC 7252 CoAP",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D15-new-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「 专题：LoRaWAN 节点固件实现（CoAP…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「 专题：LoRaWAN 节点固件实现（CoAP…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「 专题：LoRaWAN 节点固件实现（CoAP…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「 专题：LoRaWAN 节点固件实现（CoAP…」核对：OTAA 3 次内入网 | 是否满足「OTAA 3 次内入网」 | 命令 `tcpdump -i any -nn 'udp port 1700' -w… | 通过 / 需复核（D15-new-009） |
| 检查维度 5 | 「 专题：LoRaWAN 节点固件实现（CoAP…」核对：连续 100 帧丢包 <2% | 是否满足「连续 100 帧丢包 <2%」 | 命令 `tcpdump -i any -nn 'udp port 1700' -w… | 通过 / 需复核（D15-new-009） |

## 预算与权限边界表（D15-new-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 755 token / 输出约 395 token | 按示例单价折算 USD 0.0007；种子 6035 示例：帧长 43 B、CRC16=0xC7A3、RSSI -80 dBm、退避 1 s、输入约 755 token/输出约 395 token（示例单价折算 USD 0.0007） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -80 dBm，帧长 43 B，CRC16=0xC7A3 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D15-new-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D15-new-009）

- **误区 1：** 把「频点/同步字/功率不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D15-new-009）。纠正：AppKey 字节序或日志泄露（记录 D15-new-009）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D15-new-009）。纠正：占空比超限（记录 D15-new-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AppKey 字节序或日志泄露，必须保留失败输出与 diff（D15-new-009）。纠正：RX 窗口因时钟漂移错过（记录 D15-new-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6035 示例：帧长 43 B、CRC16=0xC7A3、RSSI -80 dBm、退避 1 s、输入约 755 token/输出约 395 token（示例单价折算 USD 0.0007） 仅作口径说明，上板需仪器与环境记录（D15-new-009）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D15-new-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D15-new-009）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D15-new-009）。

## 验收核对表（D15-new-009）

- [ ] OTAA 3 次内入网（D15-new-009）
- [ ] 连续 100 帧丢包 <2%（D15-new-009）
- [ ] 占空比合规（D15-new-009）
- [ ] AppKey 不落日志（D15-new-009）
- [ ] 节点 60 s 内 attach 成功且 state=child/router（D15-new-009）
- [ ] CoAP GET 在 2 s 内收到 2.05（D15-new-009）
- [ ] 已保存 `tcpdump -i any -nn 'udp port 1700' -w lorawan.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D15-new-009）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D15-new-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D15-new-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D15-new-009）

## 延伸阅读（D15-new-009）

- 配套深化页：[r05-deepen-009-fw-lorawan-node-handoff.md](r05-deepen-009-fw-lorawan-node-handoff.md)
- 同模块关联：[r05-012-fw-esp-now-mesh.md](r05-012-fw-esp-now-mesh.md)
- 跨模块阅读 D18：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)

## 来源与核验日期（D15-new-009）

以下来源用于「 专题：LoRaWAN 节点固件实现（CoAP…」 口径核对（记录 D15-new-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-009）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-009）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-009）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-009）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-009）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-009）

---

**上一篇**：[嵌入式以太网 PHY 驱动与链路——面向Wi-Fi 配网的操作与验收](./r05-008-fw-eth-link.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[抓包分析项目GNSS NMEA 解析固件实现指南](./r05-010-fw-gnss-nmea.md)
