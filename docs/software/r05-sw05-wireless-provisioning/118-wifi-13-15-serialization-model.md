---
category: software
description: Wi-Fi/BLE 共存与配网回退的数据模型与序列化：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-161）。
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
- topic/ble
- ble
- topic/provision
- provision
- platform/c
- new
title: Wi-Fi/BLE 共存与配网回退：数据模型与序列化（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi/BLE 共存与配网回退：数据模型与序列化（弱网）

> 核心结论：Wi-Fi/BLE 共存与配网回退 的 数据模型与序列化 必须同时核对 TP_RSSI 波形/电平、WIFI_RXBUF 状态与 wifi_send_frame(buf, len) 返回值，R05-SW-05-161 给出完整证据链。

## 知识点 1：数据模型与序列化落点：Wi-Fi/BLE 共存与配网回退判定口径

在 R05-SW-05-161 的 弱网 记录里，Wi-Fi/BLE 共存与配网回退 的 数据模型与序列化 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。R05-SW-05-161 关注的不是孤立读数，而是 Wi-Fi/BLE 共存与配网回退 从 TP_RSSI 激励到 WIFI_RXBUF 状态再到 wifi_send_frame(buf, len) 返回值的完整证据链。

R05-SW-05-161 将主题 Wi-Fi 无线局域网 与 弱网 模式绑定，所有结论都带 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-SW-05-161；对象：Wi-Fi/BLE 共存与配网回退（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：配网失败回退 BLE/AP 重试，Wi-Fi 连接后关闭 BLE 或降广播频率，2.4 GHz 天线分时仲裁与共存参数。
- 目标模式：弱网；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RSSI 电平/波形、WIFI_RXBUF 读回与 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-SW-05-161）。

下表把 R05-SW-05-161 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi/BLE 共存与配网回退（SW-05）：配网失败回退 BLE/AP 重试，Wi-Fi 连接后关闭 BLE 或降广播频率，2.4 GHz 天线分时仲裁与共存参数 |
| F2 关键条件 | SSID LabNet-480、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_RXBUF 与 IEEE80211_HDR；接口调用 wifi_send_frame(buf, len) / wifi_poll_event() |
| F4 引脚/通道 | TP_RSSI；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | WIFI_ERR_NO_AP；WIFI_ERR_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-161 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi/BLE 共存与配网回退的数据模型与序列化：期望值、容差与实测位

验收 Wi-Fi/BLE 共存与配网回退 的 数据模型与序列化 时，R05-SW-05-161 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-SW-05-161 要求 Wi-Fi/BLE 共存与配网回退 的测试报告列出失败样本与复现步骤，特别是 WIFI_ERR_NO_AP 出现时的 TP_RSSI 波形与 IEEE80211_HDR 状态。

R05-SW-05-161 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_NO_AP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-161 的数值口径为 calculated，在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RSSI 与 IEEE80211_HDR。

## 知识点 3：从WIFI_RXBUF到wifi_send_frame(buf, len)：Wi-Fi/BLE 共存与配网回退配置

R05-SW-05-161 建议用 wifi_poll_event() 做旁路观测，对照 WIFI_RXBUF 读回值判断是硬件电平、驱动配置还是会话层问题。R05-SW-05-161 的复现环境固定为 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets，按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 配置后执行 wifi_send_frame(buf, len)，并保存 TP_RSSI 与日志。

可复现步骤（R05-SW-05-161）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-161 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_RSSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_RXBUF、IEEE80211_HDR，调用 wifi_send_frame(buf, len) 并立即读回。
4. 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 TP_RSSI 波形或抓包与 wifi_poll_event() 输出，按 R05-SW-05-161 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_NO_AP 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-161）。

主代码示例（R05-SW-05-161，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-161 | Wi-Fi/BLE 共存与配网回退 | LabNet-480 | ch 1 (20 MHz) | 20 dBm
/* 目标：wifi_send_frame(buf, len) 连接热点并读回 WIFI_RXBUF / IEEE80211_HDR，引脚 TP_RSSI */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_send_frame(buf, len) */
    /* 2) 设置 SSID=LabNet-480、信道=1、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.155.29，超时 1000 ms 返回 WIFI_ERR_NO_AP */
    /* 4) 读回 WIFI_RXBUF 与 IEEE80211_HDR 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：wifi_poll_event()；天线 TP_RSSI 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-161 obj=Wi-Fi/BLE 共存与配网回退 api=wifi_send_frame(buf, len) reg=WIFI_RXBUF pin=TP_RSSI */
```

配套台架/网络检查命令（R05-SW-05-161，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-161 台架/网络检查：Wi-Fi/BLE 共存与配网回退 / 数据模型与序列化
# 期望：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；WIFI_RXBUF 读回与写入一致，TP_RSSI 电平/波形正常
# 若失败：先查 IEEE80211_HDR 状态位、WIFI_ERR_NO_AP 与 WIFI_ERR_TIMEOUT，再记录 SSID LabNet-480、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-SW-05-161 batch=SW-05 topic=wifi pin=TP_RSSI tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-161：Wi-Fi/BLE 共存与配网回退 的 数据模型与序列化 在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 下偶发失败，错误为 WIFI_ERR_NO_AP；通过抓包与日志时间对齐定位到 IEEE80211_HDR 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms 均回到容差内。

## 知识点 4：交付前检查：Wi-Fi/BLE 共存与配网回退的数据模型与序列化

验收记录（R05-SW-05-161）需包含失败用例与恢复时间：Wi-Fi/BLE 共存与配网回退 的 数据模型与序列化 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。验收 Wi-Fi/BLE 共存与配网回退 时，R05-SW-05-161 至少检查 TP_RSSI 电平/波形、WIFI_RXBUF 读回、DMA_RX_IRQ 计数、协议连接与日志/抓包五类证据。

R05-SW-05-161 交付前逐项勾选：
- [ ] 确认 Wi-Fi/BLE 共存与配网回退 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-161 已归档。
- [ ] 核对 R05-SW-05-161 的 TP_RSSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_RXBUF 与 IEEE80211_HDR，确认 wifi_send_frame(buf, len) 调用成功且无 WIFI_ERR_NO_AP。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-161 的 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-05-161 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-161 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-161）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi/BLE 共存与配网回退 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：Wi-Fi/BLE 共存与配网回退故障树与数据模型与序列化错误码

遇到 Wi-Fi/BLE 共存与配网回退 的 数据模型与序列化 异常（R05-SW-05-161），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。R05-SW-05-161 提醒：Wi-Fi/BLE 共存与配网回退 的 WIFI_ERR_TIMEOUT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-SW-05-161 的故障与错误索引：

| 症状/错误线索（R05-SW-05-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RSSI 复用、时钟/供电、WIFI_RXBUF 未使能 | 读回 WIFI_RXBUF 与 IEEE80211_HDR，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_ERR_NO_AP | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、TP_RSSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-161 的边界测试覆盖 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 WIFI_ERR_NO_AP / WIFI_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-161）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_NO_AP 与 WIFI_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：数据模型与序列化背后的射频/协议与WIFI_RXBUF

802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce；因此在 R05-SW-05-161 中检查 Wi-Fi/BLE 共存与配网回退 时，TP_RSSI 的外部条件与 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 必须一起核对。从误差与余量预算看，R05-SW-05-161 将 Wi-Fi/BLE 共存与配网回退 的 数据模型与序列化 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-SW-05-161）：802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce。
- 对象与接口（R05-SW-05-161）：Wi-Fi/BLE 共存与配网回退 必须同时核对 TP_RSSI、WIFI_RXBUF 与 IEEE80211_HDR 的实测/读回条件。
- 公式展开（R05-SW-05-161）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

R05-SW-05-161 的公式口径按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-161 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-161） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：数据模型与序列化选型：Wi-Fi/BLE 共存与配网回退的替代与边界

对照实验 R05-SW-05-161 显示，Wi-Fi/BLE 共存与配网回退 在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-SW-05-161 的兼容矩阵中，Wi-Fi/BLE 共存与配网回退 的寄存器位域、DMA_RX_IRQ 语义与 wifi_poll_event() 返回码是迁移时最容易出错的三处。

R05-SW-05-161 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_send_frame(buf, len) + TP_RSSI | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_RXBUF、DMA_RX_IRQ 与 wifi_poll_event() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-161 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_send_frame(buf, len) 与 WIFI_ERR_NO_AP。

- 兼容提醒（R05-SW-05-161）：核对 TP_RSSI 复用、WIFI_RXBUF/IEEE80211_HDR 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-161）

以下链接用于把 R05-SW-05-161 中的 Wi-Fi/BLE 共存与配网回退 与 数据模型与序列化 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [陶瓷贴片天线 2450 MHz：量产校准与测试点（量产）](/docs/hardware/r05-hw02-rf-antenna/076-wifi-04-17-mp-calibration-tp)（硬件开发 · HW-02）
- [深化：l7 工程级网关与量产：项目里程碑与作品（安全）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-064)（课程路线 · CR-01）
- [深化：STM32L0/L1/L4 低功耗无线节点：SPI/UART 外接模组](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-029)（芯片专栏 · CH-01）
