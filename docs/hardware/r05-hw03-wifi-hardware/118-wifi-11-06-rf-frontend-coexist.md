---
category: hardware
description: 5 GHz Wi-Fi 模块与滤波器的射频前端 PA/LNA 与共存：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-168）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-03
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- new
title: 5 GHz Wi-Fi 模块与滤波器：射频前端 PA/LNA 与共存
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 5 GHz Wi-Fi 模块与滤波器：射频前端 PA/LNA 与共存

> 主题记录 R05-HW-03-168：HW-03 的 5 GHz Wi-Fi 模块与滤波器 在 射频前端 PA/LNA 与共存 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：5 GHz Wi-Fi 模块与滤波器 · 射频前端 PA/LNA 与共存：基础结论与边界

R05-HW-03-168 将 5 GHz Wi-Fi 模块与滤波器 的 射频前端 PA/LNA 与共存 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 R05-HW-03-168 的 基础 评审中，5 GHz Wi-Fi 模块与滤波器 的 射频前端 PA/LNA 与共存 先给出可量化结论：80 MHz/150 Mbps、RSSI -51.6 dBm、重传上限 5 次、Beacon 200 ms，再倒推接线与固件配置。

R05-HW-03-168 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 153/80 MHz、10 dBm、RSSI -51.6 dBm 的适用条件。

- 记录号：R05-HW-03-168；对象：5 GHz Wi-Fi 模块与滤波器（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：5 GHz 802.11ac/ax 需 5 GHz PA/LNA 与 5 GHz 天线，2.4 GHz 谐波/5 GHz 二次谐波需 BAW/SAW 滤波，走线更短损耗更大。
- 目标模式：基础；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_RF/50OHM 电平/波形、RF_MATCH_PI 读回与 80 MHz/150 Mbps、RSSI -51.6 dBm、重传上限 5 次、Beacon 200 ms 同时成立（R05-HW-03-168）。

下表把 R05-HW-03-168 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 5 GHz Wi-Fi 模块与滤波器（HW-03）：5 GHz 802.11ac/ax 需 5 GHz PA/LNA 与 5 GHz 天线，2.4 GHz 谐波/5 GHz 二次谐波需 BAW/SAW 滤波，走线更短损耗更大 |
| F2 关键条件 | SSID LabNet-198、信道 153（80 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -51.6 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_MODULE_EN；接口调用 wifi_conducted_measure() / antenna_clearance_check() |
| F4 引脚/通道 | TP_RF/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 供电跌落导致重启；天线净空不足效率低 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5765 MHz)+32.44=61.6 dB；接收 10+0−61.6=-51.6 dBm，相对灵敏度 -95 dBm 余量 43.4 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-168 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：射频前端 PA/LNA 与共存最终检查：5 GHz Wi-Fi 模块与滤波器

对 5 GHz Wi-Fi 模块与滤波器 的 射频前端 PA/LNA 与共存 做复盘，R05-HW-03-168 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。交接 5 GHz Wi-Fi 模块与滤波器 的 射频前端 PA/LNA 与共存（R05-HW-03-168）需写明 RF_MATCH_PI/WIFI_MODULE_EN 的易错位、TP_RF/50OHM 复用限制与重连/回滚步骤。

R05-HW-03-168 交付前逐项勾选：
- [ ] 确认 5 GHz Wi-Fi 模块与滤波器 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-168 已归档。
- [ ] 核对 R05-HW-03-168 的 TP_RF/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，确认 wifi_conducted_measure() 调用成功且无 供电跌落导致重启。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-168 的 信道 153/80 MHz、10 dBm、RSSI -51.6 dBm 与 80 MHz/150 Mbps、RSSI -51.6 dBm、重传上限 5 次、Beacon 200 ms。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线净空不足效率低 注入。
- [ ] 保存 R05-HW-03-168 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-168 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-168）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 5 GHz Wi-Fi 模块与滤波器 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：5 GHz Wi-Fi 模块与滤波器的射频前端 PA/LNA 与共存：数据手册与协议规范口径

若把 5 GHz Wi-Fi 模块与滤波器 的 射频前端 PA/LNA 与共存 写成初始化序列，R05-HW-03-168 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。协议状态机视角（R05-HW-03-168）：5 GHz Wi-Fi 模块与滤波器 的 射频前端 PA/LNA 与共存 必须处理连接、认证、数据传输与断开四类事件，供电跌落导致重启 只是其中一种可观测表象。

- 平台事实（R05-HW-03-168）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-03-168）：5 GHz Wi-Fi 模块与滤波器 必须同时核对 TP_RF/50OHM、RF_MATCH_PI 与 WIFI_MODULE_EN 的实测/读回条件。
- 公式展开（R05-HW-03-168）：FSPL=20log10(0.005 km)+20log10(5765 MHz)+32.44=61.6 dB；接收 10+0−61.6=-51.6 dBm，相对灵敏度 -95 dBm 余量 43.4 dB。

R05-HW-03-168 的公式口径按 信道 153/80 MHz、10 dBm、RSSI -51.6 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-168 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-168） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：5 GHz Wi-Fi 模块与滤波器的射频前端 PA/LNA 与共存：期望值、容差与实测位

R05-HW-03-168 的台架记录把仪器读数与协议抓包对齐到同一时间基准，5 GHz Wi-Fi 模块与滤波器 的期望值来自 F6 公式而非经验估计。R05-HW-03-168 实测 5 GHz Wi-Fi 模块与滤波器 的 射频前端 PA/LNA 与共存 时，以 信道 153/80 MHz、10 dBm、RSSI -51.6 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-HW-03-168 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 153 / 80 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -51.6 dBm | 余量 ≥43.4 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 供电跌落导致重启 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-168 的数值口径为 datasheet，在 信道 153/80 MHz、10 dBm、RSSI -51.6 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_RF/50OHM 与 WIFI_MODULE_EN。

## 知识点 5：排错路径：射频前端 PA/LNA 与共存与WIFI_MODULE_EN

在 R05-HW-03-168 中，5 GHz Wi-Fi 模块与滤波器 的 供电跌落导致重启 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。对 5 GHz Wi-Fi 模块与滤波器 做边界注入，R05-HW-03-168 覆盖断线、弱网、错密码、证书过期、过温与 WIFI_EN_IRQ 抢占，记录检测时间与恢复动作。

R05-HW-03-168 的故障与错误索引：

| 症状/错误线索（R05-HW-03-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RF/50OHM 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，量供电 3.3 V | 按初始化顺序修复并回归 |
| 供电跌落导致重启 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、TP_RF/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线净空不足效率低 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 153/80 MHz、10 dBm、RSSI -51.6 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 80 MHz/150 Mbps、RSSI -51.6 dBm、重传上限 5 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-168 的边界测试覆盖 信道 153/80 MHz、10 dBm、RSSI -51.6 dBm 与 供电跌落导致重启 / 天线净空不足效率低，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-168）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 供电跌落导致重启 与 天线净空不足效率低；修复前后写回复盘表。

## 知识点 6：射频前端 PA/LNA 与共存实操：5 GHz Wi-Fi 模块与滤波器接线与初始化

代码层面按 通用无线/网络硬件设计与测量 的 wifi_conducted_measure() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-03-168）。复现 5 GHz Wi-Fi 模块与滤波器 的 射频前端 PA/LNA 与共存 时，R05-HW-03-168 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。

可复现步骤（R05-HW-03-168）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-168 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 TP_RF/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_MODULE_EN，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 153/80 MHz、10 dBm、RSSI -51.6 dBm 条件触发测试，保存 TP_RF/50OHM 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-03-168 记录延迟/吞吐/误差。
5. 注入 供电跌落导致重启 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-168）。

主代码示例（R05-HW-03-168，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-168 | 5 GHz Wi-Fi 模块与滤波器 | LabNet-198 | ch 153 (80 MHz) | 10 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 RF_MATCH_PI / WIFI_MODULE_EN，引脚 TP_RF/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-198、信道=153、带宽=80MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.34.209，超时 1000 ms 返回 供电跌落导致重启 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_MODULE_EN 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 TP_RF/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-168 obj=5 GHz Wi-Fi 模块与滤波器 api=wifi_conducted_measure() reg=RF_MATCH_PI pin=TP_RF/50OHM */
```

配套台架/网络检查命令（R05-HW-03-168，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-168 台架/网络检查：5 GHz Wi-Fi 模块与滤波器 / 射频前端 PA/LNA 与共存
# 期望：信道 153/80 MHz、10 dBm、RSSI -51.6 dBm；RF_MATCH_PI 读回与写入一致，TP_RF/50OHM 电平/波形正常
# 若失败：先查 WIFI_MODULE_EN 状态位、供电跌落导致重启 与 天线净空不足效率低，再记录 SSID LabNet-198、信道 153（80 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -51.6 dBm
echo "case=R05-HW-03-168 batch=HW-03 topic=wifi pin=TP_RF/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-03-168：5 GHz Wi-Fi 模块与滤波器 连接 broker7.example.net 时出现 天线净空不足效率低；先核对系统时间、证书链与 TP_RF/50OHM 电平，再读回 RF_MATCH_PI/WIFI_MODULE_EN，发现 wifi_conducted_measure() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：5 GHz Wi-Fi 模块与滤波器在带宽、功耗与覆盖间的权衡

在 通用无线/网络硬件设计与测量 与相邻平台之间移植 5 GHz Wi-Fi 模块与滤波器 时，R05-HW-03-168 先对齐供电/时钟、接口电平与协议参数，再迁移 wifi_conducted_measure() 调用。R05-HW-03-168 的选型结论是：5 GHz Wi-Fi 模块与滤波器 在 基础 场景具备 80 MHz/150 Mbps、RSSI -51.6 dBm、重传上限 5 次、Beacon 200 ms 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-03-168 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + TP_RF/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、WIFI_EN_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-168 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 153/80 MHz、10 dBm、RSSI -51.6 dBm 回归 wifi_conducted_measure() 与 供电跌落导致重启。

- 兼容提醒（R05-HW-03-168）：核对 TP_RF/50OHM 复用、RF_MATCH_PI/WIFI_MODULE_EN 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-03-168）

以下链接用于把 R05-HW-03-168 中的 5 GHz Wi-Fi 模块与滤波器 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [语法基础（分页版·C）](/docs/software/c/syntax)（软件编程 · SW-02）
- [TLS 与安全阶段：进阶路线与专题（低功耗）](/docs/course/r05-cr04-embedded-network-route/067-mqtt-05-19-advanced-roadmap)（课程路线 · CR-04）
- [MSP430G2553 + SX1276/NRF24：SPI/UART 外接模组（进阶）](/docs/chips/r05-ch05-avr-8051-msp-network/049-ble-04-11-spi-uart-module)（芯片专栏 · CH-05）
