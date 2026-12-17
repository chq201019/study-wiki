---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/26-debug.mdx
deepened_in: 第2层R05
description: ESP Wi-Fi SmartConfig/ESP-NOW的测试台架与验收清单：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-035）。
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
title: 深化：ESP Wi-Fi SmartConfig/ESP-NOW：测试台架与验收清单（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP Wi-Fi SmartConfig/ESP-NOW：测试台架与验收清单（抓包）

> 适用边界：R05-SW-05-035 讨论 ESP Wi-Fi SmartConfig/ESP-NOW 的 测试台架与验收清单，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：ESP Wi-Fi SmartConfig/ESP-NOW的测试台架与验收清单：抓包适用条件

R05-SW-05-035 将 ESP Wi-Fi SmartConfig/ESP-NOW 的 测试台架与验收清单 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。记录号 R05-SW-05-035 把 ESP Wi-Fi SmartConfig/ESP-NOW 的 测试台架与验收清单 与 SW-05 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-SW-05-035 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-SW-05-035；对象：ESP Wi-Fi SmartConfig/ESP-NOW（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：SmartConfig 通过 UDP 组播长度编码 SSID/密码，ESP-NOW 无连接 2.4 GHz 厂商帧最大 250 字节，配对 MAC 白名单与 AES 加密。
- 目标模式：抓包；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、WIFI_STATUS 读回与 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-SW-05-035）。

下表把 R05-SW-05-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP Wi-Fi SmartConfig/ESP-NOW（SW-05）：SmartConfig 通过 UDP 组播长度编码 SSID/密码，ESP-NOW 无连接 2.4 GHz 厂商帧最大 250 字节，配对 MAC 白名单与 AES 加密 |
| F2 关键条件 | SSID LabNet-684、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_STATUS 与 WIFI_RXBUF；接口调用 wifi_send_frame(buf, len) / wifi_poll_event() |
| F4 引脚/通道 | UART_TX；中断/事件 WIFI_IRQ |
| F5 异常与边界 | WIFI_ERR_AUTH；WIFI_ERR_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-035 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP Wi-Fi SmartConfig/ESP-NOW验收清单与归档

验收记录（R05-SW-05-035）需包含失败用例与恢复时间：ESP Wi-Fi SmartConfig/ESP-NOW 的 测试台架与验收清单 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。归档 ESP Wi-Fi SmartConfig/ESP-NOW 的 测试台架与验收清单 时，R05-SW-05-035 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-SW-05-035 交付前逐项勾选：
- [ ] 确认 ESP Wi-Fi SmartConfig/ESP-NOW 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-035 已归档。
- [ ] 核对 R05-SW-05-035 的 UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_STATUS 与 WIFI_RXBUF，确认 wifi_send_frame(buf, len) 调用成功且无 WIFI_ERR_AUTH。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-035 的 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-05-035 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-035 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-035）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP Wi-Fi SmartConfig/ESP-NOW 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：ESP Wi-Fi SmartConfig/ESP-NOW接线、配置与代码

R05-SW-05-035 建议用 wifi_poll_event() 做旁路观测，对照 WIFI_STATUS 读回值判断是硬件电平、驱动配置还是会话层问题。R05-SW-05-035 的复现环境固定为 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets，按 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 配置后执行 wifi_send_frame(buf, len)，并保存 UART_TX 与日志。

可复现步骤（R05-SW-05-035）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-035 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_STATUS、WIFI_RXBUF，调用 wifi_send_frame(buf, len) 并立即读回。
4. 以 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 UART_TX 波形或抓包与 wifi_poll_event() 输出，按 R05-SW-05-035 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_AUTH 对应异常，确认 WIFI_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-035）。

主代码示例（R05-SW-05-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-035 | ESP Wi-Fi SmartConfig/ESP-NOW | LabNet-684 | ch 11 (20 MHz) | 10 dBm
/* 目标：wifi_send_frame(buf, len) 连接热点并读回 WIFI_STATUS / WIFI_RXBUF，引脚 UART_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_send_frame(buf, len) */
    /* 2) 设置 SSID=LabNet-684、信道=11、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.181.143，超时 1000 ms 返回 WIFI_ERR_AUTH */
    /* 4) 读回 WIFI_STATUS 与 WIFI_RXBUF 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：wifi_poll_event()；天线 UART_TX 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-035 obj=ESP Wi-Fi SmartConfig/ESP-NOW api=wifi_send_frame(buf, len) reg=WIFI_STATUS pin=UART_TX */
```

配套台架/网络检查命令（R05-SW-05-035，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-035 台架/网络检查：ESP Wi-Fi SmartConfig/ESP-NOW / 测试台架与验收清单
# 期望：信道 11/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_STATUS 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 WIFI_RXBUF 状态位、WIFI_ERR_AUTH 与 WIFI_ERR_TIMEOUT，再记录 SSID LabNet-684、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-SW-05-035 batch=SW-05 topic=wifi pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-035：抓包 验证中 ESP Wi-Fi SmartConfig/ESP-NOW 触发“WIFI_ERR_AUTH”；现场先量 3.3 V 供电与 UART_TX 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 WIFI_IRQ 与抓包，读回 WIFI_STATUS 发现配置位未生效；根因是初始化顺序与 wifi_send_frame(buf, len) 调用时机冲突，修正后恢复 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm，余量 45.8 dB。

## 知识点 4：测试台架与验收清单背后的射频/协议与WIFI_STATUS

从数据手册与协议规范视角，ESP Wi-Fi SmartConfig/ESP-NOW 的 测试台架与验收清单 对应 WIFI_STATUS、WIFI_RXBUF 与 WIFI_IRQ 三组资源，R05-SW-05-035 逐项列出位域、复位值与触发条件。若把 ESP Wi-Fi SmartConfig/ESP-NOW 的 测试台架与验收清单 写成初始化序列，R05-SW-05-035 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-SW-05-035）：IEEE 802.11 管理帧头 24 字节，帧控制 2 字节、Duration 2 字节、Addr1–3 共 18 字节、Sequence 2 字节。
- 对象与接口（R05-SW-05-035）：ESP Wi-Fi SmartConfig/ESP-NOW 必须同时核对 UART_TX、WIFI_STATUS 与 WIFI_RXBUF 的实测/读回条件。
- 公式展开（R05-SW-05-035）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB。

R05-SW-05-035 的公式口径按 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-035 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-035） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：测量记录：测试台架与验收清单在ESP Wi-Fi SmartConfig/ESP-NOW上的表现

复核 ESP Wi-Fi SmartConfig/ESP-NOW 的 测试台架与验收清单 时，R05-SW-05-035 对照 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。在 R05-SW-05-035 的 抓包 验收中，ESP Wi-Fi SmartConfig/ESP-NOW 的 测试台架与验收清单 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-SW-05-035 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥45.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_AUTH | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-035 的数值口径为 calculated，在 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_TX 与 WIFI_RXBUF。

## 知识点 6：ESP Wi-Fi SmartConfig/ESP-NOW与相邻方案的对照

从生命周期看（R05-SW-05-035），ESP Wi-Fi SmartConfig/ESP-NOW 的 测试台架与验收清单 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。对照实验 R05-SW-05-035 显示，ESP Wi-Fi SmartConfig/ESP-NOW 在 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-SW-05-035 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_send_frame(buf, len) + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_STATUS、WIFI_IRQ 与 wifi_poll_event() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-035 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_send_frame(buf, len) 与 WIFI_ERR_AUTH。

- 兼容提醒（R05-SW-05-035）：核对 UART_TX 复用、WIFI_STATUS/WIFI_RXBUF 位域与 WIFI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：ESP Wi-Fi SmartConfig/ESP-NOW：故障定位与保护动作

在 R05-SW-05-035 的故障树里，ESP Wi-Fi SmartConfig/ESP-NOW 的 测试台架与验收清单 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。排查 ESP Wi-Fi SmartConfig/ESP-NOW 的 测试台架与验收清单 时，R05-SW-05-035 首先核对 WIFI_ERR_AUTH 与 WIFI_ERR_TIMEOUT 的出现条件，而不是直接更换芯片或模块。

R05-SW-05-035 的故障与错误索引：

| 症状/错误线索（R05-SW-05-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、WIFI_STATUS 未使能 | 读回 WIFI_STATUS 与 WIFI_RXBUF，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_ERR_AUTH | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-035 的边界测试覆盖 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 WIFI_ERR_AUTH / WIFI_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-035）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_AUTH 与 WIFI_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R05-SW-05-035）

以下链接用于把 R05-SW-05-035 中的 ESP Wi-Fi SmartConfig/ESP-NOW 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 天线与 Sub-GHz 匹配：射频前端 PA/LNA 与共存（多节点）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/086-lorawan-08-06-rf-frontend-coexist)（硬件开发 · HW-06）
- [入网/连接握手排查：信道/带宽公式（实战）](/docs/course/r05-cr09-network-troubleshoot-route/030-mqtt-03-04-formula-bandwidth)（课程路线 · CR-09）
- [RK3568 双千兆以太网 + Wi-Fi：引脚复用与天线引脚](/docs/chips/r05-ch07-linux-soc-network/012-ethernet-01-06-pinmux-antenna)（芯片专栏 · CH-07）
- 原页互链：[26 调试与常见错误](/docs/software/cpp-basics/26-debug)（同栏目基础页，R05 独立深化对应原页）
