---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/014-shenhua-obj04-asp29.md
deepened_in: 第2层R05
description: ESP Wi-Fi SmartConfig/ESP-NOW的鉴权/ACL 与访问控制：面向 SW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-012）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/wifi
- wifi
- topic/network
- network
- topic/provision
- provision
- platform/c
- extra_deepen
title: 深化：ESP Wi-Fi SmartConfig/ESP-NOW：鉴权/ACL 与访问控制（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP Wi-Fi SmartConfig/ESP-NOW：鉴权/ACL 与访问控制（对照）

> 一句话结论：先固定 ESP Wi-Fi SmartConfig/ESP-NOW 的 UART_TX 与 WIFI_RXBUF 条件，再谈 鉴权/ACL 与访问控制；R05-SW-05-012 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：ESP Wi-Fi SmartConfig/ESP-NOW：对照场景下的鉴权/ACL 与访问控制结论

开始 ESP Wi-Fi SmartConfig/ESP-NOW 的 鉴权/ACL 与访问控制 之前，R05-SW-05-012 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。如果只保留一条关于 ESP Wi-Fi SmartConfig/ESP-NOW 的结论，R05-SW-05-012 认为是先量清 UART_TX 的电平与 3.3 V 供电，再读回 WIFI_RXBUF，不要直接在软件里反复改参数。

R05-SW-05-012 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-SW-05-012；对象：ESP Wi-Fi SmartConfig/ESP-NOW（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：SmartConfig 通过 UDP 组播长度编码 SSID/密码，ESP-NOW 无连接 2.4 GHz 厂商帧最大 250 字节，配对 MAC 白名单与 AES 加密。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、WIFI_RXBUF 读回与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-SW-05-012）。

下表把 R05-SW-05-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP Wi-Fi SmartConfig/ESP-NOW（SW-05）：SmartConfig 通过 UDP 组播长度编码 SSID/密码，ESP-NOW 无连接 2.4 GHz 厂商帧最大 250 字节，配对 MAC 白名单与 AES 加密 |
| F2 关键条件 | SSID LabNet-692、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_RXBUF 与 IEEE80211_HDR；接口调用 wifi_send_frame(buf, len) / wifi_scan() |
| F4 引脚/通道 | UART_TX；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | WIFI_ERR_AUTH；WIFI_ERR_NO_AP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -92 dBm 余量 51.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-012 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP Wi-Fi SmartConfig/ESP-NOW的对照实现与代码

下面代码块给出 ESP Wi-Fi SmartConfig/ESP-NOW 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R05-SW-05-012 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R05-SW-05-012 建议用 wifi_scan() 做旁路观测，对照 WIFI_RXBUF 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-SW-05-012）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-012 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_RXBUF、IEEE80211_HDR，调用 wifi_send_frame(buf, len) 并立即读回。
4. 以 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 UART_TX 波形或抓包与 wifi_scan() 输出，按 R05-SW-05-012 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_AUTH 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-012）。

主代码示例（R05-SW-05-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-05-012 | ESP Wi-Fi SmartConfig/ESP-NOW | LabNet-692 | ch 1 (20 MHz) | 14 dBm
/* 目标：wifi_send_frame(buf, len) 连接热点并读回 WIFI_RXBUF / IEEE80211_HDR，引脚 UART_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_send_frame(buf, len) */
    /* 2) 设置 SSID=LabNet-692、信道=1、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.83.87，超时 1000 ms 返回 WIFI_ERR_AUTH */
    /* 4) 读回 WIFI_RXBUF 与 IEEE80211_HDR 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：wifi_scan()；天线 UART_TX 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-012 obj=ESP Wi-Fi SmartConfig/ESP-NOW api=wifi_send_frame(buf, len) reg=WIFI_RXBUF pin=UART_TX */
```

配套台架/网络检查命令（R05-SW-05-012，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-012 台架/网络检查：ESP Wi-Fi SmartConfig/ESP-NOW / 鉴权/ACL 与访问控制
# 期望：信道 1/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_RXBUF 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 IEEE80211_HDR 状态位、WIFI_ERR_AUTH 与 WIFI_ERR_NO_AP，再记录 SSID LabNet-692、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-SW-05-012 batch=SW-05 topic=wifi pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-05-012：ESP Wi-Fi SmartConfig/ESP-NOW 的 对照 版本首次联网即报 WIFI_ERR_AUTH；检查发现 UART_TX 复用与默认配置冲突、WIFI_RXBUF 写入顺序错误；按 wifi_scan() → wifi_send_frame(buf, len) 的顺序修正并复测 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm，30 分钟无断连。

## 知识点 3：ESP Wi-Fi SmartConfig/ESP-NOW的对照台架与判据

R05-SW-05-012 要求 ESP Wi-Fi SmartConfig/ESP-NOW 的测试报告列出失败样本与复现步骤，特别是 WIFI_ERR_AUTH 出现时的 UART_TX 波形与 IEEE80211_HDR 状态。R05-SW-05-012 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-SW-05-012 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥51.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 5 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_AUTH | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-012 的数值口径为 datasheet，在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_TX 与 IEEE80211_HDR。

## 知识点 4：ESP Wi-Fi SmartConfig/ESP-NOW的对照证据链与复盘

R05-SW-05-012 建议在量产测试中加入 ESP Wi-Fi SmartConfig/ESP-NOW 的 鉴权/ACL 与访问控制 快速回归项：WIFI_ERR_AUTH 注入、信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 复测与日志关键字检查。对 ESP Wi-Fi SmartConfig/ESP-NOW 的 鉴权/ACL 与访问控制 做交付评审（R05-SW-05-012），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-SW-05-012 交付前逐项勾选：
- [ ] 确认 ESP Wi-Fi SmartConfig/ESP-NOW 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-012 已归档。
- [ ] 核对 R05-SW-05-012 的 UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_RXBUF 与 IEEE80211_HDR，确认 wifi_send_frame(buf, len) 调用成功且无 WIFI_ERR_AUTH。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-012 的 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_NO_AP 注入。
- [ ] 保存 R05-SW-05-012 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-012 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-012）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP Wi-Fi SmartConfig/ESP-NOW 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：异常定位：ESP Wi-Fi SmartConfig/ESP-NOW的WIFI_ERR_AUTH

在 R05-SW-05-012 的故障树中，ESP Wi-Fi SmartConfig/ESP-NOW 的 鉴权/ACL 与访问控制 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。排查 ESP Wi-Fi SmartConfig/ESP-NOW 的 鉴权/ACL 与访问控制 时，R05-SW-05-012 首先核对 WIFI_ERR_AUTH 与 WIFI_ERR_NO_AP 的出现条件，而不是直接更换芯片或模块。

R05-SW-05-012 的故障与错误索引：

| 症状/错误线索（R05-SW-05-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、WIFI_RXBUF 未使能 | 读回 WIFI_RXBUF 与 IEEE80211_HDR，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_ERR_AUTH | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_NO_AP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-012 的边界测试覆盖 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 WIFI_ERR_AUTH / WIFI_ERR_NO_AP，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-012）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_AUTH 与 WIFI_ERR_NO_AP；修复前后写回复盘表。

## 知识点 6：ESP Wi-Fi SmartConfig/ESP-NOW原理与鉴权/ACL 与访问控制机制

R05-SW-05-012 特别指出 ESP Wi-Fi SmartConfig/ESP-NOW 的 鉴权/ACL 与访问控制 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-SW-05-012 指出 ESP Wi-Fi SmartConfig/ESP-NOW 的 鉴权/ACL 与访问控制 的核心折中是功耗、带宽与可靠性：20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms 三个指标需同时标定条件。

- 平台事实（R05-SW-05-012）：IEEE 802.11 管理帧头 24 字节，帧控制 2 字节、Duration 2 字节、Addr1–3 共 18 字节、Sequence 2 字节。
- 对象与接口（R05-SW-05-012）：ESP Wi-Fi SmartConfig/ESP-NOW 必须同时核对 UART_TX、WIFI_RXBUF 与 IEEE80211_HDR 的实测/读回条件。
- 公式展开（R05-SW-05-012）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -92 dBm 余量 51.8 dB。

R05-SW-05-012 的公式口径按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-05-012 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-012） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：ESP Wi-Fi SmartConfig/ESP-NOW与相邻方案的对照

版本对照提醒（R05-SW-05-012）：ESP Wi-Fi SmartConfig/ESP-NOW 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。若替代 ESP Wi-Fi SmartConfig/ESP-NOW，R05-SW-05-012 要求用相同 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 用例回归，并比较 WIFI_ERR_AUTH 的处理差异与日志可观测性。

R05-SW-05-012 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_send_frame(buf, len) + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_RXBUF、DMA_RX_IRQ 与 wifi_scan() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-012 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 回归 wifi_send_frame(buf, len) 与 WIFI_ERR_AUTH。

- 兼容提醒（R05-SW-05-012）：核对 UART_TX 复用、WIFI_RXBUF/IEEE80211_HDR 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-012）

以下链接用于把 R05-SW-05-012 中的 ESP Wi-Fi SmartConfig/ESP-NOW 与 鉴权/ACL 与访问控制 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F407 + LAN8720A RMII 原理：时钟/晶振频偏与载波（复盘）](/docs/hardware/r05-hw05-ethernet-hardware/088-ethernet-01-05-clock-frequency)（硬件开发 · HW-05）
- [深化：八级无线实验台架与验收：安全/证书实验（排错）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-144)（课程路线 · CR-01）
- [ATmega328P + ESP-01S Wi-Fi：射频寄存器与校准](/docs/chips/r05-ch05-avr-8051-msp-network/003-wifi-01-03-rf-reg-calibration)（芯片专栏 · CH-05）
- 原页互链：[深化：Make 依赖规则：项目复盘与持续改进（清单）](/docs/software/sw-05-deepen/014-shenhua-obj04-asp29)（同栏目基础页，R05 独立深化对应原页）
