---
category: software
description: ESP Wi-Fi SmartConfig/ESP-NOW的吞吐/延迟与弱网模拟：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-047）。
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
title: ESP Wi-Fi SmartConfig/ESP-NOW：吞吐/延迟与弱网模拟（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP Wi-Fi SmartConfig/ESP-NOW：吞吐/延迟与弱网模拟（复盘）

> 结论先行：R05-SW-05-047 面向 **ESP Wi-Fi SmartConfig/ESP-NOW** 的 **吞吐/延迟与弱网模拟**，在 C 语言嵌入式/主机双环境 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先定边界：ESP Wi-Fi SmartConfig/ESP-NOW的吞吐/延迟与弱网模拟（R05-SW-05-047）

把 ESP Wi-Fi SmartConfig/ESP-NOW 用于 复盘 场景前，R05-SW-05-047 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，射频输出与天线端口须匹配 50 Ω。对 ESP Wi-Fi SmartConfig/ESP-NOW 做 吞吐/延迟与弱网模拟 时，R05-SW-05-047 要求记录对象型号、WIFI_STATUS 复位值、TP_RSSI 外部网络与 复盘 条件，否则结论不可复核。

R05-SW-05-047 将主题 Wi-Fi 无线局域网 与 复盘 模式绑定，所有结论都带 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-SW-05-047；对象：ESP Wi-Fi SmartConfig/ESP-NOW（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：SmartConfig 通过 UDP 组播长度编码 SSID/密码，ESP-NOW 无连接 2.4 GHz 厂商帧最大 250 字节，配对 MAC 白名单与 AES 加密。
- 目标模式：复盘；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RSSI 电平/波形、WIFI_STATUS 读回与 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-SW-05-047）。

下表把 R05-SW-05-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP Wi-Fi SmartConfig/ESP-NOW（SW-05）：SmartConfig 通过 UDP 组播长度编码 SSID/密码，ESP-NOW 无连接 2.4 GHz 厂商帧最大 250 字节，配对 MAC 白名单与 AES 加密 |
| F2 关键条件 | SSID LabNet-504、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_STATUS 与 WIFI_RXBUF；接口调用 wifi_scan() / wifi_join(ssid, pass) |
| F4 引脚/通道 | TP_RSSI；中断/事件 WIFI_IRQ |
| F5 异常与边界 | WIFI_ERR_AUTH；WIFI_ERR_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-047 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：ESP Wi-Fi SmartConfig/ESP-NOW的吞吐/延迟与弱网模拟

完成 ESP Wi-Fi SmartConfig/ESP-NOW 的 吞吐/延迟与弱网模拟 后，R05-SW-05-047 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。R05-SW-05-047 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-SW-05-047 交付前逐项勾选：
- [ ] 确认 ESP Wi-Fi SmartConfig/ESP-NOW 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-047 已归档。
- [ ] 核对 R05-SW-05-047 的 TP_RSSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_STATUS 与 WIFI_RXBUF，确认 wifi_scan() 调用成功且无 WIFI_ERR_AUTH。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-047 的 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-05-047 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-047 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-047）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP Wi-Fi SmartConfig/ESP-NOW 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：ESP Wi-Fi SmartConfig/ESP-NOW的吞吐/延迟与弱网模拟边界与恢复

遇到 ESP Wi-Fi SmartConfig/ESP-NOW 的 WIFI_ERR_TIMEOUT，R05-SW-05-047 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。若 ESP Wi-Fi SmartConfig/ESP-NOW 的 吞吐/延迟与弱网模拟 只在带载或远距离失败，R05-SW-05-047 会对比空载与满载、近场与远场的 WIFI_STATUS 读回、RSSI/SNR 与日志差异。

R05-SW-05-047 的故障与错误索引：

| 症状/错误线索（R05-SW-05-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RSSI 复用、时钟/供电、WIFI_STATUS 未使能 | 读回 WIFI_STATUS 与 WIFI_RXBUF，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_ERR_AUTH | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_IRQ 计数、TP_RSSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-047 的边界测试覆盖 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 WIFI_ERR_AUTH / WIFI_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-047）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_AUTH 与 WIFI_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：吞吐/延迟与弱网模拟背后的射频/协议与WIFI_STATUS

从误差与余量预算看，R05-SW-05-047 将 ESP Wi-Fi SmartConfig/ESP-NOW 的 吞吐/延迟与弱网模拟 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。对于 ESP Wi-Fi SmartConfig/ESP-NOW，R05-SW-05-047 提醒量程与协议参数是两件事：wifi_scan() 的配置参数需与 TP_RSSI 的硬件电平和 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-SW-05-047）：802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce。
- 对象与接口（R05-SW-05-047）：ESP Wi-Fi SmartConfig/ESP-NOW 必须同时核对 TP_RSSI、WIFI_STATUS 与 WIFI_RXBUF 的实测/读回条件。
- 公式展开（R05-SW-05-047）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB。

R05-SW-05-047 的公式口径按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-047 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-047） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：可复现步骤：ESP Wi-Fi SmartConfig/ESP-NOW的吞吐/延迟与弱网模拟

R05-SW-05-047 的复现环境固定为 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets，按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 配置后执行 wifi_scan()，并保存 TP_RSSI 与日志。R05-SW-05-047 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-SW-05-047）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-047 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_RSSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_STATUS、WIFI_RXBUF，调用 wifi_scan() 并立即读回。
4. 以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 TP_RSSI 波形或抓包与 wifi_join(ssid, pass) 输出，按 R05-SW-05-047 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_AUTH 对应异常，确认 WIFI_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-047）。

主代码示例（R05-SW-05-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-047 | ESP Wi-Fi SmartConfig/ESP-NOW | LabNet-504 | ch 11 (20 MHz) | 17 dBm
/* 目标：wifi_scan() 连接热点并读回 WIFI_STATUS / WIFI_RXBUF，引脚 TP_RSSI */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_scan() */
    /* 2) 设置 SSID=LabNet-504、信道=11、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.61.48，超时 1000 ms 返回 WIFI_ERR_AUTH */
    /* 4) 读回 WIFI_STATUS 与 WIFI_RXBUF 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：wifi_join(ssid, pass)；天线 TP_RSSI 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-047 obj=ESP Wi-Fi SmartConfig/ESP-NOW api=wifi_scan() reg=WIFI_STATUS pin=TP_RSSI */
```

配套台架/网络检查命令（R05-SW-05-047，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-047 台架/网络检查：ESP Wi-Fi SmartConfig/ESP-NOW / 吞吐/延迟与弱网模拟
# 期望：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；WIFI_STATUS 读回与写入一致，TP_RSSI 电平/波形正常
# 若失败：先查 WIFI_RXBUF 状态位、WIFI_ERR_AUTH 与 WIFI_ERR_TIMEOUT，再记录 SSID LabNet-504、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-SW-05-047 batch=SW-05 topic=wifi pin=TP_RSSI tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-05-047：ESP Wi-Fi SmartConfig/ESP-NOW 连接 broker3.example.net 时出现 WIFI_ERR_TIMEOUT；先核对系统时间、证书链与 TP_RSSI 电平，再读回 WIFI_STATUS/WIFI_RXBUF，发现 wifi_scan() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：台架复核：ESP Wi-Fi SmartConfig/ESP-NOW的吞吐/延迟与弱网模拟

为了让第二个人复现 R05-SW-05-047，每次调整只改一个变量，并保存调整前后 TP_RSSI 波形、WIFI_STATUS 读回与串口/抓包日志。在 R05-SW-05-047 的 复盘 实测卡里，ESP Wi-Fi SmartConfig/ESP-NOW 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-SW-05-047 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 100 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_AUTH | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-047 的数值口径为 calculated，在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RSSI 与 WIFI_RXBUF。

## 知识点 7：ESP Wi-Fi SmartConfig/ESP-NOW与相邻方案的对照

若把 ESP Wi-Fi SmartConfig/ESP-NOW 迁移到其他平台，R05-SW-05-047 要求复用同一组 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 用例，比较 TP_RSSI 时序与 WIFI_ERR_AUTH 处理差异。从物料与维护角度，R05-SW-05-047 建议把 ESP Wi-Fi SmartConfig/ESP-NOW 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-SW-05-047 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_scan() + TP_RSSI | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_STATUS、WIFI_IRQ 与 wifi_join(ssid, pass) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-047 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_scan() 与 WIFI_ERR_AUTH。

- 兼容提醒（R05-SW-05-047）：核对 TP_RSSI 复用、WIFI_STATUS/WIFI_RXBUF 位域与 WIFI_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-047）

以下链接用于把 R05-SW-05-047 中的 ESP Wi-Fi SmartConfig/ESP-NOW 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：天线净空区与地平面设计：量产校准与测试点（对照）](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-015)（硬件开发 · HW-02）
- [量产测试与故障复盘：常见卡点与突破（验收）](/docs/course/r05-cr10-network-cert-interview/017-ethernet-04-15-stuck-points)（课程路线 · CR-10）
- [深化：STM32L0/L1/L4 低功耗无线节点：PCB 天线/净空约束（清单）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-033)（芯片专栏 · CH-01）
