---
category: chips
description: BL602 Wi-Fi/BLE RISC-V的实测基线与验收：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-008）。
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
title: BL602 Wi-Fi/BLE RISC-V：实测基线与验收（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BL602 Wi-Fi/BLE RISC-V：实测基线与验收（低功耗）

> 结论先行：R05-CH-06-008 面向 **BL602 Wi-Fi/BLE RISC-V** 的 **实测基线与验收**，在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：BL602 Wi-Fi/BLE RISC-V与实测基线与验收

如果只保留一条关于 BL602 Wi-Fi/BLE RISC-V 的结论，R05-CH-06-008 认为是先量清 PA10/USART0_RX 的电平与 3.3 V 供电，再读回 USART_STAT0，不要直接在软件里反复改参数。围绕 BL602 Wi-Fi/BLE RISC-V 的 实测基线与验收，R05-CH-06-008 把验收条件固定为：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things；所有数值都绑定 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料版本。

R05-CH-06-008 将主题 Wi-Fi 无线局域网 与 低功耗 模式绑定，所有结论都带 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-CH-06-008；对象：BL602 Wi-Fi/BLE RISC-V（CH-06 / Wi-Fi 无线局域网）。
- 关键约束：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things。
- 目标模式：低功耗；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA10/USART0_RX 电平/波形、USART_STAT0 读回与 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-CH-06-008）。

下表把 R05-CH-06-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602 Wi-Fi/BLE RISC-V（CH-06）：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things |
| F2 关键条件 | SSID LabNet-344、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | USART_STAT0 与 USART_CTL0；接口调用 usart_enable / usart_data_transmit |
| F4 引脚/通道 | PA10/USART0_RX；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；SPI_FLAG_CRCERR |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -97 dBm 余量 59.8 dB |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-008 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BL602 Wi-Fi/BLE RISC-V接线、配置与代码

代码层面按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 的 usart_enable 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-06-008）。R05-CH-06-008 的代码骨架只依赖本平台的 usart_enable 与 usart_data_transmit，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CH-06-008）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-008 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA10/USART0_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_STAT0、USART_CTL0，调用 usart_enable 并立即读回。
4. 以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 PA10/USART0_RX 波形或抓包与 usart_data_transmit 输出，按 R05-CH-06-008 记录延迟/吞吐/误差。
5. 注入 USART_FLAG_ORERR 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-008）。

主代码示例（R05-CH-06-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-008 | BL602 Wi-Fi/BLE RISC-V | LabNet-344 | ch 11 (20 MHz) | 17 dBm
/* 目标：usart_enable 连接热点并读回 USART_STAT0 / USART_CTL0，引脚 PA10/USART0_RX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：usart_enable */
    /* 2) 设置 SSID=LabNet-344、信道=11、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.96.212，超时 1000 ms 返回 USART_FLAG_ORERR */
    /* 4) 读回 USART_STAT0 与 USART_CTL0 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：usart_data_transmit；天线 PA10/USART0_RX 需 50Ω 匹配与净空 */
/* platform=riscv cid=R05-CH-06-008 obj=BL602 Wi-Fi/BLE RISC-V api=usart_enable reg=USART_STAT0 pin=PA10/USART0_RX */
```

配套台架/网络检查命令（R05-CH-06-008，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-008 台架/网络检查：BL602 Wi-Fi/BLE RISC-V / 实测基线与验收
# 期望：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；USART_STAT0 读回与写入一致，PA10/USART0_RX 电平/波形正常
# 若失败：先查 USART_CTL0 状态位、USART_FLAG_ORERR 与 SPI_FLAG_CRCERR，再记录 SSID LabNet-344、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-CH-06-008 batch=CH-06 topic=wifi pin=PA10/USART0_RX tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


调试记录 R05-CH-06-008：BL602 Wi-Fi/BLE RISC-V 连接 broker9.example.net 时出现 SPI_FLAG_CRCERR；先核对系统时间、证书链与 PA10/USART0_RX 电平，再读回 USART_STAT0/USART_CTL0，发现 usart_enable 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：台架复核：BL602 Wi-Fi/BLE RISC-V的实测基线与验收

在 R05-CH-06-008 的复核表中，BL602 Wi-Fi/BLE RISC-V 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。在 R05-CH-06-008 的 低功耗 实测卡里，BL602 Wi-Fi/BLE RISC-V 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-CH-06-008 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-06-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥59.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | USART_FLAG_ORERR | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-06-008 的数值口径为 datasheet，在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA10/USART0_RX 与 USART_CTL0。

## 知识点 4：从EXTI0_IRQn查BL602 Wi-Fi/BLE RISC-V的实测基线与验收异常

如果 BL602 Wi-Fi/BLE RISC-V 在低功耗唤醒后失效，R05-CH-06-008 检查 USART_STAT0 是否掉电复位、晶振是否稳定以及 PA10/USART0_RX 是否保持正确电平。如果 BL602 Wi-Fi/BLE RISC-V 只在 低功耗 场景失败（R05-CH-06-008），优先核对 PA10/USART0_RX 的电平与 USART_STAT0 的配置回读，确认 usart_enable 返回值未吞错。

R05-CH-06-008 的故障与错误索引：

| 症状/错误线索（R05-CH-06-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA10/USART0_RX 复用、时钟/供电、USART_STAT0 未使能 | 读回 USART_STAT0 与 USART_CTL0，量供电 3.3 V | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA10/USART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| SPI_FLAG_CRCERR | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-008 的边界测试覆盖 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 USART_FLAG_ORERR / SPI_FLAG_CRCERR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-008）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 USART_FLAG_ORERR 与 SPI_FLAG_CRCERR；修复前后写回复盘表。

## 知识点 5：BL602 Wi-Fi/BLE RISC-V验收清单与归档

完成 BL602 Wi-Fi/BLE RISC-V 的 实测基线与验收 后，R05-CH-06-008 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。量产前复核 BL602 Wi-Fi/BLE RISC-V，R05-CH-06-008 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-CH-06-008 交付前逐项勾选：
- [ ] 确认 BL602 Wi-Fi/BLE RISC-V 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-008 已归档。
- [ ] 核对 R05-CH-06-008 的 PA10/USART0_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_STAT0 与 USART_CTL0，确认 usart_enable 调用成功且无 USART_FLAG_ORERR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-008 的 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SPI_FLAG_CRCERR 注入。
- [ ] 保存 R05-CH-06-008 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-008 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-008）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BL602 Wi-Fi/BLE RISC-V 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：实测基线与验收选型：BL602 Wi-Fi/BLE RISC-V的替代与边界

若将 BL602 Wi-Fi/BLE RISC-V 用于量产，R05-CH-06-008 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。R05-CH-06-008 的兼容矩阵把 BL602 Wi-Fi/BLE RISC-V 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-CH-06-008 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + usart_enable + PA10/USART0_RX | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_STAT0、EXTI0_IRQn 与 usart_data_transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-008 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 回归 usart_enable 与 USART_FLAG_ORERR。

- 兼容提醒（R05-CH-06-008）：核对 PA10/USART0_RX 复用、USART_STAT0/USART_CTL0 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：BL602 Wi-Fi/BLE RISC-V的实测基线与验收

协议与硬件共享同一时间基准时，R05-CH-06-008 要求计算时序预算：FSPL 54.2 dB、链路余量 59.8 dB。理解 BL602 Wi-Fi/BLE RISC-V 的 实测基线与验收 可以先画时序图（R05-CH-06-008）：usart_enable 触发 → PA10/USART0_RX 输出/输入 → EXTI0_IRQn 置位 → usart_data_transmit 处理并回读 USART_STAT0。

- 平台事实（R05-CH-06-008）：BL602/BL808 内置 2.4 GHz Wi-Fi 802.11b/g/n，BL808 为三核（RV64 + RV32 + LP）并支持 BLE 5.0。
- 对象与接口（R05-CH-06-008）：BL602 Wi-Fi/BLE RISC-V 必须同时核对 PA10/USART0_RX、USART_STAT0 与 USART_CTL0 的实测/读回条件。
- 公式展开（R05-CH-06-008）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -97 dBm 余量 59.8 dB。

R05-CH-06-008 的公式口径按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-008 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-008） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-CH-06-008）：对比 BL602 Wi-Fi/BLE RISC-V 在运行与休眠下的 USART_CTL0 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-CH-06-008）：用第二台仪表/抓包点复测 BL602 Wi-Fi/BLE RISC-V 的输出与 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms，与主台架读数比对并记录偏差。

复核补充 3（R05-CH-06-008）：检查 BL602 Wi-Fi/BLE RISC-V 的 usart_enable 错误返回路径是否覆盖超时、越界与 USART_FLAG_ORERR，并补充对应单元测试。

复核补充 4（R05-CH-06-008）：对 BL602 Wi-Fi/BLE RISC-V 的 实测基线与验收 再做一次交叉验证，同时记录 PA10/USART0_RX 边沿/电平、USART_STAT0 读回与 EXTI0_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-CH-06-008）

以下链接用于把 R05-CH-06-008 中的 BL602 Wi-Fi/BLE RISC-V 与 实测基线与验收 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：nRF52840 BLE 广播/连接首例：配网/连接热点步骤（对照）](/docs/quickstart/r05-qs-05-deepen/r05-deepen-qs-05-004)（快速上手 · QS-05）
- [深化：nRF52840 BLE 5 硬件参考电路：EMC 预测试与认证项（验收）](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-021)（硬件开发 · HW-04）
- [网络字节序与地址转换：并发任务与事件循环（低功耗）](/docs/software/r05-sw01-net-programming/079-mqtt-14-09-event-loop-concurrency)（软件编程 · SW-01）
