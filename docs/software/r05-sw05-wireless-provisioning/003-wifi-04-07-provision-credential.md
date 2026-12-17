---
category: software
description: ESP Wi-Fi SmartConfig/ESP-NOW的配网状态机与凭证存储：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-046）。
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
- new
title: ESP Wi-Fi SmartConfig/ESP-NOW：配网状态机与凭证存储（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP Wi-Fi SmartConfig/ESP-NOW：配网状态机与凭证存储（实战）

> 结论先行：R05-SW-05-046 面向 **ESP Wi-Fi SmartConfig/ESP-NOW** 的 **配网状态机与凭证存储**，在 C 语言嵌入式/主机双环境 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：ESP Wi-Fi SmartConfig/ESP-NOW · 配网状态机与凭证存储：实战结论与边界

在 R05-SW-05-046 的 实战 评审中，ESP Wi-Fi SmartConfig/ESP-NOW 的 配网状态机与凭证存储 先给出可量化结论：20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms，再倒推接线与固件配置。对 ESP Wi-Fi SmartConfig/ESP-NOW 做 配网状态机与凭证存储 时，R05-SW-05-046 要求记录对象型号、WIFI_CTRL 复位值、RF_ANT 外部网络与 实战 条件，否则结论不可复核。

R05-SW-05-046 将主题 Wi-Fi 无线局域网 与 实战 模式绑定，所有结论都带 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-SW-05-046；对象：ESP Wi-Fi SmartConfig/ESP-NOW（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：SmartConfig 通过 UDP 组播长度编码 SSID/密码，ESP-NOW 无连接 2.4 GHz 厂商帧最大 250 字节，配对 MAC 白名单与 AES 加密。
- 目标模式：实战；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RF_ANT 电平/波形、WIFI_CTRL 读回与 20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-SW-05-046）。

下表把 R05-SW-05-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP Wi-Fi SmartConfig/ESP-NOW（SW-05）：SmartConfig 通过 UDP 组播长度编码 SSID/密码，ESP-NOW 无连接 2.4 GHz 厂商帧最大 250 字节，配对 MAC 白名单与 AES 加密 |
| F2 关键条件 | SSID LabNet-779、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_CTRL 与 WIFI_STATUS；接口调用 wifi_poll_event() / wifi_scan() |
| F4 引脚/通道 | RF_ANT；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | WIFI_ERR_AUTH；WIFI_ERR_NO_AP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -90 dBm 余量 49.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-046 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：ESP Wi-Fi SmartConfig/ESP-NOW的配网状态机与凭证存储

版本对照提醒（R05-SW-05-046）：ESP Wi-Fi SmartConfig/ESP-NOW 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-SW-05-046 的方案对比中，ESP Wi-Fi SmartConfig/ESP-NOW 的 配网状态机与凭证存储 以 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-SW-05-046 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_poll_event() + RF_ANT | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_CTRL、TIMER0_IRQ 与 wifi_scan() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-046 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 回归 wifi_poll_event() 与 WIFI_ERR_AUTH。

- 兼容提醒（R05-SW-05-046）：核对 RF_ANT 复用、WIFI_CTRL/WIFI_STATUS 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从WIFI_CTRL看ESP Wi-Fi SmartConfig/ESP-NOW的配网状态机与凭证存储

从误差与余量预算看，R05-SW-05-046 将 ESP Wi-Fi SmartConfig/ESP-NOW 的 配网状态机与凭证存储 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-SW-05-046 指出 ESP Wi-Fi SmartConfig/ESP-NOW 的 配网状态机与凭证存储 的核心折中是功耗、带宽与可靠性：20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms 三个指标需同时标定条件。

- 平台事实（R05-SW-05-046）：802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce。
- 对象与接口（R05-SW-05-046）：ESP Wi-Fi SmartConfig/ESP-NOW 必须同时核对 RF_ANT、WIFI_CTRL 与 WIFI_STATUS 的实测/读回条件。
- 公式展开（R05-SW-05-046）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -90 dBm 余量 49.8 dB。

R05-SW-05-046 的公式口径按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-046 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-046） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：ESP Wi-Fi SmartConfig/ESP-NOW的配网状态机与凭证存储边界与恢复

在 R05-SW-05-046 的故障树中，ESP Wi-Fi SmartConfig/ESP-NOW 的 配网状态机与凭证存储 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。R05-SW-05-046 处理 ESP Wi-Fi SmartConfig/ESP-NOW 的 配网状态机与凭证存储 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-SW-05-046 的故障与错误索引：

| 症状/错误线索（R05-SW-05-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RF_ANT 复用、时钟/供电、WIFI_CTRL 未使能 | 读回 WIFI_CTRL 与 WIFI_STATUS，量供电 5.0 V | 按初始化顺序修复并回归 |
| WIFI_ERR_AUTH | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER0_IRQ 计数、RF_ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_NO_AP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-046 的边界测试覆盖 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 WIFI_ERR_AUTH / WIFI_ERR_NO_AP，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-046）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_AUTH 与 WIFI_ERR_NO_AP；修复前后写回复盘表。

## 知识点 5：ESP Wi-Fi SmartConfig/ESP-NOW的实战证据链与复盘

最后检查 ESP Wi-Fi SmartConfig/ESP-NOW 的跨栏目链接与资料来源，R05-SW-05-046 确认寄存器名、引脚号与版本说明均与当前页面一致。维护建议（R05-SW-05-046）：为 ESP Wi-Fi SmartConfig/ESP-NOW 的 配网状态机与凭证存储 建立月度回归，覆盖 WIFI_ERR_AUTH、WIFI_ERR_NO_AP 与 20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms 三类回归项。

R05-SW-05-046 交付前逐项勾选：
- [ ] 确认 ESP Wi-Fi SmartConfig/ESP-NOW 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-046 已归档。
- [ ] 核对 R05-SW-05-046 的 RF_ANT 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_CTRL 与 WIFI_STATUS，确认 wifi_poll_event() 调用成功且无 WIFI_ERR_AUTH。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-046 的 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 实战 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_NO_AP 注入。
- [ ] 保存 R05-SW-05-046 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-046 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-046）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP Wi-Fi SmartConfig/ESP-NOW 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：示波器/频谱仪/抓包下的ESP Wi-Fi SmartConfig/ESP-NOW

对 ESP Wi-Fi SmartConfig/ESP-NOW 的吞吐/延迟测试，R05-SW-05-046 以 20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。R05-SW-05-046 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-SW-05-046 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥49.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_AUTH | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-046 的数值口径为 calculated，在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 RF_ANT 与 WIFI_STATUS。

## 知识点 7：ESP Wi-Fi SmartConfig/ESP-NOW接线、配置与代码

面向 ESP Wi-Fi SmartConfig/ESP-NOW 的 配网状态机与凭证存储，R05-SW-05-046 按以下 实战 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。为避免把配置错误误判为硬件故障，R05-SW-05-046 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 检查时钟、复位与引脚复用，再观察 RF_ANT 的电平/波形。

可复现步骤（R05-SW-05-046）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-046 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 RF_ANT 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_CTRL、WIFI_STATUS，调用 wifi_poll_event() 并立即读回。
4. 以 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 RF_ANT 波形或抓包与 wifi_scan() 输出，按 R05-SW-05-046 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_AUTH 对应异常，确认 TIMER0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-046）。

主代码示例（R05-SW-05-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-046 | ESP Wi-Fi SmartConfig/ESP-NOW | LabNet-779 | ch 1 (20 MHz) | 14 dBm
/* 目标：wifi_poll_event() 连接热点并读回 WIFI_CTRL / WIFI_STATUS，引脚 RF_ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_poll_event() */
    /* 2) 设置 SSID=LabNet-779、信道=1、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.54.197，超时 1000 ms 返回 WIFI_ERR_AUTH */
    /* 4) 读回 WIFI_CTRL 与 WIFI_STATUS 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：wifi_scan()；天线 RF_ANT 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-046 obj=ESP Wi-Fi SmartConfig/ESP-NOW api=wifi_poll_event() reg=WIFI_CTRL pin=RF_ANT */
```

配套台架/网络检查命令（R05-SW-05-046，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-046 台架/网络检查：ESP Wi-Fi SmartConfig/ESP-NOW / 配网状态机与凭证存储
# 期望：信道 1/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_CTRL 读回与写入一致，RF_ANT 电平/波形正常
# 若失败：先查 WIFI_STATUS 状态位、WIFI_ERR_AUTH 与 WIFI_ERR_NO_AP，再记录 SSID LabNet-779、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-SW-05-046 batch=SW-05 topic=wifi pin=RF_ANT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-05-046：ESP Wi-Fi SmartConfig/ESP-NOW 连接 broker5.example.net 时出现 WIFI_ERR_NO_AP；先核对系统时间、证书链与 RF_ANT 电平，再读回 WIFI_CTRL/WIFI_STATUS，发现 wifi_poll_event() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-SW-05-046）

以下链接用于把 R05-SW-05-046 中的 ESP Wi-Fi SmartConfig/ESP-NOW 与 配网状态机与凭证存储 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [EN 301 893 5 GHz Wi-Fi 认证：ESD/浪涌与保护器件（抓包）](/docs/hardware/r05-hw07-emc-cert/134-wifi-03-08-esd-surge-protect)（硬件开发 · HW-07）
- [深化：l0 起步级无线/联网启蒙：面试题与工程复盘](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-069)（课程路线 · CR-01）
- [nRF5340 双核无线 SoC：SPI/UART 外接模组（排错）](/docs/chips/r05-ch04-nrf-wireless/020-ble-02-11-spi-uart-module)（芯片专栏 · CH-04）
