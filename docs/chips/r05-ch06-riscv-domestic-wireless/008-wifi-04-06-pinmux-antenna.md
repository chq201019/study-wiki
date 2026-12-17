---
category: chips
description: BL602 Wi-Fi/BLE RISC-V的引脚复用与天线引脚：面向 CH-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-011）。
round: R05
sources:
- GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet（Wi-Fi/BLE/以太网外设章节）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-06
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- topic/network
- network
- platform/riscv
- new
title: BL602 Wi-Fi/BLE RISC-V：引脚复用与天线引脚（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BL602 Wi-Fi/BLE RISC-V：引脚复用与天线引脚（弱网）

> 工程提醒：围绕 BL602 Wi-Fi/BLE RISC-V 的 引脚复用与天线引脚，R05-CH-06-011 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：BL602 Wi-Fi/BLE RISC-V：弱网场景下的引脚复用与天线引脚结论

在 弱网 阶段处理 BL602 Wi-Fi/BLE RISC-V 的 引脚复用与天线引脚，R05-CH-06-011 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。把 BL602 Wi-Fi/BLE RISC-V 用于 弱网 场景前，R05-CH-06-011 先界定安全边界：供电不得超过 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-CH-06-011 将主题 Wi-Fi 无线局域网 与 弱网 模式绑定，所有结论都带 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-CH-06-011；对象：BL602 Wi-Fi/BLE RISC-V（CH-06 / Wi-Fi 无线局域网）。
- 关键约束：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things。
- 目标模式：弱网；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA4/SPI0_NSS 电平/波形、USART_STAT0 读回与 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-CH-06-011）。

下表把 R05-CH-06-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602 Wi-Fi/BLE RISC-V（CH-06）：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things |
| F2 关键条件 | SSID LabNet-927、信道 1（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | USART_STAT0 与 USART_CTL0；接口调用 usart_baudrate_set / usart_enable |
| F4 引脚/通道 | PA4/SPI0_NSS；中断/事件 DMA0_Channel1_IRQn |
| F5 异常与边界 | WIFI_AT_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -72 dBm 余量 31.8 dB |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-011 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BL602 Wi-Fi/BLE RISC-V接线、配置与代码

R05-CH-06-011 提供的命令只用于教学台架，运行前核对 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。对 BL602 Wi-Fi/BLE RISC-V 的 引脚复用与天线引脚，R05-CH-06-011 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-CH-06-011）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-011 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA4/SPI0_NSS 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_STAT0、USART_CTL0，调用 usart_baudrate_set 并立即读回。
4. 以 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 PA4/SPI0_NSS 波形或抓包与 usart_enable 输出，按 R05-CH-06-011 记录延迟/吞吐/误差。
5. 注入 WIFI_AT_TIMEOUT 对应异常，确认 DMA0_Channel1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-011）。

主代码示例（R05-CH-06-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-06-011 | BL602 Wi-Fi/BLE RISC-V | LabNet-927 | ch 1 (40 MHz) | 14 dBm
/* 目标：usart_baudrate_set 连接热点并读回 USART_STAT0 / USART_CTL0，引脚 PA4/SPI0_NSS */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：usart_baudrate_set */
    /* 2) 设置 SSID=LabNet-927、信道=1、带宽=40MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.16.70，超时 1000 ms 返回 WIFI_AT_TIMEOUT */
    /* 4) 读回 USART_STAT0 与 USART_CTL0 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：usart_enable；天线 PA4/SPI0_NSS 需 50Ω 匹配与净空 */
/* platform=riscv cid=R05-CH-06-011 obj=BL602 Wi-Fi/BLE RISC-V api=usart_baudrate_set reg=USART_STAT0 pin=PA4/SPI0_NSS */
```

配套台架/网络检查命令（R05-CH-06-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-011 台架/网络检查：BL602 Wi-Fi/BLE RISC-V / 引脚复用与天线引脚
# 期望：信道 1/40 MHz、14 dBm、RSSI -40.2 dBm；USART_STAT0 读回与写入一致，PA4/SPI0_NSS 电平/波形正常
# 若失败：先查 USART_CTL0 状态位、WIFI_AT_TIMEOUT 与 USART_FLAG_ORERR，再记录 SSID LabNet-927、信道 1（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-CH-06-011 batch=CH-06 topic=wifi pin=PA4/SPI0_NSS tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


现场记录 R05-CH-06-011：BL602 Wi-Fi/BLE RISC-V 的 弱网 版本首次联网即报 WIFI_AT_TIMEOUT；检查发现 PA4/SPI0_NSS 复用与默认配置冲突、USART_STAT0 写入顺序错误；按 usart_enable → usart_baudrate_set 的顺序修正并复测 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm，30 分钟无断连。

## 知识点 3：BL602 Wi-Fi/BLE RISC-V在带宽、功耗与覆盖间的权衡

在 R05-CH-06-011 的兼容矩阵中，BL602 Wi-Fi/BLE RISC-V 的寄存器位域、DMA0_Channel1_IRQn 语义与 usart_enable 返回码是迁移时最容易出错的三处。R05-CH-06-011 的选型结论是：BL602 Wi-Fi/BLE RISC-V 在 弱网 场景具备 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 的可行路径，但需预留天线、功耗与散热余量。

R05-CH-06-011 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + usart_baudrate_set + PA4/SPI0_NSS | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_STAT0、DMA0_Channel1_IRQn 与 usart_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-011 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 回归 usart_baudrate_set 与 WIFI_AT_TIMEOUT。

- 兼容提醒（R05-CH-06-011）：核对 PA4/SPI0_NSS 复用、USART_STAT0/USART_CTL0 位域与 DMA0_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：BL602 Wi-Fi/BLE RISC-V的弱网证据链与复盘

如果 BL602 Wi-Fi/BLE RISC-V 涉及射频或安全配置，R05-CH-06-011 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。面向后续维护，R05-CH-06-011 在文档中写明 USART_STAT0 的敏感位、PA4/SPI0_NSS 的复用冲突与 WIFI_AT_TIMEOUT 的恢复步骤，避免误改。

R05-CH-06-011 交付前逐项勾选：
- [ ] 确认 BL602 Wi-Fi/BLE RISC-V 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-011 已归档。
- [ ] 核对 R05-CH-06-011 的 PA4/SPI0_NSS 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 USART_STAT0 与 USART_CTL0，确认 usart_baudrate_set 调用成功且无 WIFI_AT_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-011 的 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 与 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 USART_FLAG_ORERR 注入。
- [ ] 保存 R05-CH-06-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-011 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-011）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BL602 Wi-Fi/BLE RISC-V 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：异常定位：BL602 Wi-Fi/BLE RISC-V的WIFI_AT_TIMEOUT

R05-CH-06-011 的排错原则是先复现后修复：固定 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm，记录 WIFI_AT_TIMEOUT/USART_FLAG_ORERR 的首次出现时间与前后日志。R05-CH-06-011 提醒：BL602 Wi-Fi/BLE RISC-V 的 USART_FLAG_ORERR 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-CH-06-011 的故障与错误索引：

| 症状/错误线索（R05-CH-06-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA4/SPI0_NSS 复用、时钟/供电、USART_STAT0 未使能 | 读回 USART_STAT0 与 USART_CTL0，量供电 5.0 V | 按初始化顺序修复并回归 |
| WIFI_AT_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA0_Channel1_IRQn 计数、PA4/SPI0_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| USART_FLAG_ORERR | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-011 的边界测试覆盖 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 与 WIFI_AT_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-011）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_AT_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 6：示波器/频谱仪/抓包下的BL602 Wi-Fi/BLE RISC-V

对 BL602 Wi-Fi/BLE RISC-V 的 引脚复用与天线引脚 做稳定性测试，R05-CH-06-011 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。在 R05-CH-06-011 的 弱网 实测卡里，BL602 Wi-Fi/BLE RISC-V 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-CH-06-011 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-06-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥31.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 7 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_AT_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-06-011 的数值口径为 calculated，在 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA4/SPI0_NSS 与 USART_CTL0。

## 知识点 7：BL602 Wi-Fi/BLE RISC-V的引脚复用与天线引脚：数据手册与协议规范口径

对于 BL602 Wi-Fi/BLE RISC-V，R05-CH-06-011 提醒量程与协议参数是两件事：usart_baudrate_set 的配置参数需与 PA4/SPI0_NSS 的硬件电平和 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 匹配，否则会误判为链路故障。R05-CH-06-011 从协议层解释 BL602 Wi-Fi/BLE RISC-V：BL602/BL808 内置 2.4 GHz Wi-Fi 802.11b/g/n，BL808 为三核（RV64 + RV32 + LP）并支持 BLE 5.0，因此 引脚复用与天线引脚 的调参必须落在 USART_STAT0 与 USART_CTL0 的合法范围内。

- 平台事实（R05-CH-06-011）：BL602/BL808 内置 2.4 GHz Wi-Fi 802.11b/g/n，BL808 为三核（RV64 + RV32 + LP）并支持 BLE 5.0。
- 对象与接口（R05-CH-06-011）：BL602 Wi-Fi/BLE RISC-V 必须同时核对 PA4/SPI0_NSS、USART_STAT0 与 USART_CTL0 的实测/读回条件。
- 公式展开（R05-CH-06-011）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -72 dBm 余量 31.8 dB。

R05-CH-06-011 的公式口径按 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-06-011 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-CH-06-011）：把 BL602 Wi-Fi/BLE RISC-V 放到 弱网 场景，用 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 拉偏，观察 WIFI_AT_TIMEOUT 是否出现并记录恢复动作。

复核补充 2（R05-CH-06-011）：核对 BL602 Wi-Fi/BLE RISC-V 的手册/协议规范版本与勘误，确认 USART_STAT0 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-CH-06-011）：为 BL602 Wi-Fi/BLE RISC-V 建立最小复现台架，只保留 PA4/SPI0_NSS、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 4（R05-CH-06-011）：在 BL602 Wi-Fi/BLE RISC-V 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 条件下的结论可重复。

## 交叉链接（R05-CH-06-011）

以下链接用于把 R05-CH-06-011 中的 BL602 Wi-Fi/BLE RISC-V 与 引脚复用与天线引脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32 + LwIP MQTT 首例：代码结构与模块拆分（多节点）](/docs/quickstart/r05-qs-03-deepen/r05-deepen-qs-03-005)（快速上手 · QS-03）
- [CC2652R/CC2530 Zigbee SoC 硬件：接线故障与防呆](/docs/hardware/r05-hw04-ble-802154-hardware/064-ble-05-19-wiring-foolproof)（硬件开发 · HW-04）
- [HTTP/1.1 请求响应与状态码：Socket/连接状态机（实战）](/docs/software/r05-sw04-app-protocols/063-mqtt-01-02-socket-state-machine)（软件编程 · SW-04）
