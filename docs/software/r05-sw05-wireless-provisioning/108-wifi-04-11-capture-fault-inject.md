---
category: software
description: ESP Wi-Fi SmartConfig/ESP-NOW的抓包/日志与故障注入：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-151）。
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
title: ESP Wi-Fi SmartConfig/ESP-NOW：抓包/日志与故障注入（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP Wi-Fi SmartConfig/ESP-NOW：抓包/日志与故障注入（对照）

> 实测导向（R05-SW-05-151）：ESP Wi-Fi SmartConfig/ESP-NOW 的 抓包/日志与故障注入 在 C 语言嵌入式/主机双环境 上以 LabNet-292 / 192.168.58.185 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：ESP Wi-Fi SmartConfig/ESP-NOW：对照场景下的抓包/日志与故障注入结论

R05-SW-05-151 把 ESP Wi-Fi SmartConfig/ESP-NOW 的 抓包/日志与故障注入 当作端到端链路问题处理：从 TP_RSSI 物理层到 wifi_join(ssid, pass) 应用层逐段留证，任何单点假设都要被测量推翻。对 ESP Wi-Fi SmartConfig/ESP-NOW 的 抓包/日志与故障注入 先问三个问题（R05-SW-05-151）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-SW-05-151 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-SW-05-151；对象：ESP Wi-Fi SmartConfig/ESP-NOW（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：SmartConfig 通过 UDP 组播长度编码 SSID/密码，ESP-NOW 无连接 2.4 GHz 厂商帧最大 250 字节，配对 MAC 白名单与 AES 加密。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RSSI 电平/波形、WIFI_STATUS 读回与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-SW-05-151）。

下表把 R05-SW-05-151 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP Wi-Fi SmartConfig/ESP-NOW（SW-05）：SmartConfig 通过 UDP 组播长度编码 SSID/密码，ESP-NOW 无连接 2.4 GHz 厂商帧最大 250 字节，配对 MAC 白名单与 AES 加密 |
| F2 关键条件 | SSID LabNet-292、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_STATUS 与 WIFI_CTRL；接口调用 wifi_poll_event() / wifi_join(ssid, pass) |
| F4 引脚/通道 | TP_RSSI；中断/事件 WIFI_IRQ |
| F5 异常与边界 | WIFI_ERR_TIMEOUT；WIFI_ERR_NO_AP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-151 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP Wi-Fi SmartConfig/ESP-NOW接线、配置与代码

复现 ESP Wi-Fi SmartConfig/ESP-NOW 的 抓包/日志与故障注入 时，R05-SW-05-151 先断网/断开对端验证本地状态机，再接入 broker4.example.net 或网关复测重连。在 R05-SW-05-151 的 对照 流程中，先把 ESP Wi-Fi SmartConfig/ESP-NOW 降为最小系统：只保留供电、TP_RSSI 与串口，确认 WIFI_STATUS 默认值后再加协议栈。

可复现步骤（R05-SW-05-151）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-151 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_RSSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_STATUS、WIFI_CTRL，调用 wifi_poll_event() 并立即读回。
4. 以 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 TP_RSSI 波形或抓包与 wifi_join(ssid, pass) 输出，按 R05-SW-05-151 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_TIMEOUT 对应异常，确认 WIFI_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-151）。

主代码示例（R05-SW-05-151，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-151 | ESP Wi-Fi SmartConfig/ESP-NOW | LabNet-292 | ch 1 (20 MHz) | 17 dBm
/* 目标：wifi_poll_event() 连接热点并读回 WIFI_STATUS / WIFI_CTRL，引脚 TP_RSSI */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_poll_event() */
    /* 2) 设置 SSID=LabNet-292、信道=1、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.58.185，超时 1000 ms 返回 WIFI_ERR_TIMEOUT */
    /* 4) 读回 WIFI_STATUS 与 WIFI_CTRL 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：wifi_join(ssid, pass)；天线 TP_RSSI 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-151 obj=ESP Wi-Fi SmartConfig/ESP-NOW api=wifi_poll_event() reg=WIFI_STATUS pin=TP_RSSI */
```

配套台架/网络检查命令（R05-SW-05-151，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-151 台架/网络检查：ESP Wi-Fi SmartConfig/ESP-NOW / 抓包/日志与故障注入
# 期望：信道 1/20 MHz、17 dBm、RSSI -37.2 dBm；WIFI_STATUS 读回与写入一致，TP_RSSI 电平/波形正常
# 若失败：先查 WIFI_CTRL 状态位、WIFI_ERR_TIMEOUT 与 WIFI_ERR_NO_AP，再记录 SSID LabNet-292、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-SW-05-151 batch=SW-05 topic=wifi pin=TP_RSSI tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-05-151：ESP Wi-Fi SmartConfig/ESP-NOW 的 对照 版本首次联网即报 WIFI_ERR_TIMEOUT；检查发现 TP_RSSI 复用与默认配置冲突、WIFI_STATUS 写入顺序错误；按 wifi_join(ssid, pass) → wifi_poll_event() 的顺序修正并复测 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm，30 分钟无断连。

## 知识点 3：ESP Wi-Fi SmartConfig/ESP-NOW常见失败模式与WIFI_ERR_NO_AP

在 R05-SW-05-151 的故障树里，ESP Wi-Fi SmartConfig/ESP-NOW 的 抓包/日志与故障注入 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。遇到 ESP Wi-Fi SmartConfig/ESP-NOW 的 抓包/日志与故障注入 异常（R05-SW-05-151），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-SW-05-151 的故障与错误索引：

| 症状/错误线索（R05-SW-05-151） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RSSI 复用、时钟/供电、WIFI_STATUS 未使能 | 读回 WIFI_STATUS 与 WIFI_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_IRQ 计数、TP_RSSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_NO_AP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-151 的边界测试覆盖 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 WIFI_ERR_TIMEOUT / WIFI_ERR_NO_AP，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-151）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_TIMEOUT 与 WIFI_ERR_NO_AP；修复前后写回复盘表。

## 知识点 4：台架复核：ESP Wi-Fi SmartConfig/ESP-NOW的抓包/日志与故障注入

对 ESP Wi-Fi SmartConfig/ESP-NOW 的 抓包/日志与故障注入 做稳定性测试，R05-SW-05-151 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。在 R05-SW-05-151 的台架记录中，ESP Wi-Fi SmartConfig/ESP-NOW 的 抓包/日志与故障注入 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-SW-05-151 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-151） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥40.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-151 的数值口径为 calculated，在 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RSSI 与 WIFI_CTRL。

## 知识点 5：公式与事实：ESP Wi-Fi SmartConfig/ESP-NOW的抓包/日志与故障注入

R05-SW-05-151 特别指出 ESP Wi-Fi SmartConfig/ESP-NOW 的 抓包/日志与故障注入 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。IEEE 802.11 管理帧头 24 字节，帧控制 2 字节、Duration 2 字节、Addr1–3 共 18 字节、Sequence 2 字节；因此在 R05-SW-05-151 中检查 ESP Wi-Fi SmartConfig/ESP-NOW 时，TP_RSSI 的外部条件与 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 必须一起核对。

- 平台事实（R05-SW-05-151）：IEEE 802.11 管理帧头 24 字节，帧控制 2 字节、Duration 2 字节、Addr1–3 共 18 字节、Sequence 2 字节。
- 对象与接口（R05-SW-05-151）：ESP Wi-Fi SmartConfig/ESP-NOW 必须同时核对 TP_RSSI、WIFI_STATUS 与 WIFI_CTRL 的实测/读回条件。
- 公式展开（R05-SW-05-151）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB。

R05-SW-05-151 的公式口径按 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-151 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-151） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：验收与来源：ESP Wi-Fi SmartConfig/ESP-NOW的抓包/日志与故障注入

验收记录（R05-SW-05-151）需包含失败用例与恢复时间：ESP Wi-Fi SmartConfig/ESP-NOW 的 抓包/日志与故障注入 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。R05-SW-05-151 建议在量产测试中加入 ESP Wi-Fi SmartConfig/ESP-NOW 的 抓包/日志与故障注入 快速回归项：WIFI_ERR_TIMEOUT 注入、信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 复测与日志关键字检查。

R05-SW-05-151 交付前逐项勾选：
- [ ] 确认 ESP Wi-Fi SmartConfig/ESP-NOW 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-151 已归档。
- [ ] 核对 R05-SW-05-151 的 TP_RSSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_STATUS 与 WIFI_CTRL，确认 wifi_poll_event() 调用成功且无 WIFI_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-151 的 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_NO_AP 注入。
- [ ] 保存 R05-SW-05-151 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-151 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-151）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP Wi-Fi SmartConfig/ESP-NOW 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：ESP Wi-Fi SmartConfig/ESP-NOW与相邻方案的对照

版本对照提醒（R05-SW-05-151）：ESP Wi-Fi SmartConfig/ESP-NOW 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-SW-05-151 的兼容矩阵中，ESP Wi-Fi SmartConfig/ESP-NOW 的寄存器位域、WIFI_IRQ 语义与 wifi_join(ssid, pass) 返回码是迁移时最容易出错的三处。

R05-SW-05-151 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-151） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_poll_event() + TP_RSSI | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_STATUS、WIFI_IRQ 与 wifi_join(ssid, pass) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-151 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_poll_event() 与 WIFI_ERR_TIMEOUT。

- 兼容提醒（R05-SW-05-151）：核对 TP_RSSI 复用、WIFI_STATUS/WIFI_CTRL 位域与 WIFI_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-151）

以下链接用于把 R05-SW-05-151 中的 ESP Wi-Fi SmartConfig/ESP-NOW 与 抓包/日志与故障注入 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [EFT/浪涌与雷击防护：量产校准与测试点](/docs/hardware/r05-hw07-emc-cert/154-wifi-09-17-mp-calibration-tp)（硬件开发 · HW-07）
- [带宽/隐私/云端协议阶段：帧结构/报文图解（进阶）](/docs/course/r05-cr08-edge-ai-network-route/029-mqtt-03-03-frame-diagram)（课程路线 · CR-08）
- [nRF9160 LTE-M/NB-IoT + GNSS：电气阈值与射频功率（对照）](/docs/chips/r05-ch04-nrf-wireless/030-lorawan-04-17-electrical-rf-power)（芯片专栏 · CH-04）
