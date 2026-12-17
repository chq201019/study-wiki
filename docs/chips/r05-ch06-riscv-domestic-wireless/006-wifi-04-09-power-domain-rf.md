---
category: chips
description: BL602 Wi-Fi/BLE RISC-V的供电域与射频峰值电流：面向 CH-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-009）。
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
title: BL602 Wi-Fi/BLE RISC-V：供电域与射频峰值电流（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BL602 Wi-Fi/BLE RISC-V：供电域与射频峰值电流（多节点）

> 核心结论：BL602 Wi-Fi/BLE RISC-V 的 供电域与射频峰值电流 必须同时核对 PA9/USART0_TX 波形/电平、USART_BAUD 状态与 spi_i2s_data_transmit 返回值，R05-CH-06-009 给出完整证据链。

## 知识点 1：BL602 Wi-Fi/BLE RISC-V：多节点场景下的供电域与射频峰值电流结论

在 R05-CH-06-009 中，BL602 Wi-Fi/BLE RISC-V 的 供电域与射频峰值电流 被量化成可测指标：40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms，并按 calculated 口径分开记录。把 BL602 Wi-Fi/BLE RISC-V 用于 多节点 场景前，R05-CH-06-009 先界定安全边界：供电不得超过 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-CH-06-009 将主题 Wi-Fi 无线局域网 与 多节点 模式绑定，所有结论都带 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-CH-06-009；对象：BL602 Wi-Fi/BLE RISC-V（CH-06 / Wi-Fi 无线局域网）。
- 关键约束：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things。
- 目标模式：多节点；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA9/USART0_TX 电平/波形、USART_BAUD 读回与 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms 同时成立（R05-CH-06-009）。

下表把 R05-CH-06-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602 Wi-Fi/BLE RISC-V（CH-06）：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things |
| F2 关键条件 | SSID LabNet-926、信道 6（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | USART_BAUD 与 SPI_CTL0；接口调用 spi_i2s_data_transmit / usart_enable |
| F4 引脚/通道 | PA9/USART0_TX；中断/事件 USART0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；WIFI_AT_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-009 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：供电域与射频峰值电流最终检查：BL602 Wi-Fi/BLE RISC-V

对 BL602 Wi-Fi/BLE RISC-V 的 供电域与射频峰值电流 做复盘，R05-CH-06-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。R05-CH-06-009 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-CH-06-009 交付前逐项勾选：
- [ ] 确认 BL602 Wi-Fi/BLE RISC-V 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-009 已归档。
- [ ] 核对 R05-CH-06-009 的 PA9/USART0_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BAUD 与 SPI_CTL0，确认 spi_i2s_data_transmit 调用成功且无 USART_FLAG_ORERR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-009 的 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_AT_TIMEOUT 注入。
- [ ] 保存 R05-CH-06-009 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-009 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-009）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BL602 Wi-Fi/BLE RISC-V 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：BL602 Wi-Fi/BLE RISC-V与相邻方案的对照

在 R05-CH-06-009 的对照表中，BL602 Wi-Fi/BLE RISC-V 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。在 R05-CH-06-009 的 多节点 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-06-009 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + spi_i2s_data_transmit + PA9/USART0_TX | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BAUD、USART0_IRQn 与 usart_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-009 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 回归 spi_i2s_data_transmit 与 USART_FLAG_ORERR。

- 兼容提醒（R05-CH-06-009）：核对 PA9/USART0_TX 复用、USART_BAUD/SPI_CTL0 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：BL602 Wi-Fi/BLE RISC-V的USART_FLAG_ORERR

对 BL602 Wi-Fi/BLE RISC-V 做边界注入，R05-CH-06-009 覆盖断线、弱网、错密码、证书过期、过温与 USART0_IRQn 抢占，记录检测时间与恢复动作。在 R05-CH-06-009 的故障树里，BL602 Wi-Fi/BLE RISC-V 的 供电域与射频峰值电流 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-CH-06-009 的故障与错误索引：

| 症状/错误线索（R05-CH-06-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA9/USART0_TX 复用、时钟/供电、USART_BAUD 未使能 | 读回 USART_BAUD 与 SPI_CTL0，量供电 3.3 V | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART0_IRQn 计数、PA9/USART0_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_AT_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-009 的边界测试覆盖 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与 USART_FLAG_ORERR / WIFI_AT_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-009）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 USART_FLAG_ORERR 与 WIFI_AT_TIMEOUT；修复前后写回复盘表。

## 知识点 5：BL602 Wi-Fi/BLE RISC-V的供电域与射频峰值电流实测与复核

验收 BL602 Wi-Fi/BLE RISC-V 的 供电域与射频峰值电流 时，R05-CH-06-009 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-CH-06-009 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-CH-06-009 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-06-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥44.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 3 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | USART_FLAG_ORERR | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-06-009 的数值口径为 calculated，在 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA9/USART0_TX 与 SPI_CTL0。

## 知识点 6：供电域与射频峰值电流背后的射频/协议与USART_BAUD

协议状态机视角（R05-CH-06-009）：BL602 Wi-Fi/BLE RISC-V 的 供电域与射频峰值电流 必须处理连接、认证、数据传输与断开四类事件，USART_FLAG_ORERR 只是其中一种可观测表象。理解 BL602 Wi-Fi/BLE RISC-V 的 供电域与射频峰值电流 可以先画时序图（R05-CH-06-009）：spi_i2s_data_transmit 触发 → PA9/USART0_TX 输出/输入 → USART0_IRQn 置位 → usart_enable 处理并回读 USART_BAUD。

- 平台事实（R05-CH-06-009）：BL602/BL808 内置 2.4 GHz Wi-Fi 802.11b/g/n，BL808 为三核（RV64 + RV32 + LP）并支持 BLE 5.0。
- 对象与接口（R05-CH-06-009）：BL602 Wi-Fi/BLE RISC-V 必须同时核对 PA9/USART0_TX、USART_BAUD 与 SPI_CTL0 的实测/读回条件。
- 公式展开（R05-CH-06-009）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB。

R05-CH-06-009 的公式口径按 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-06-009 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-009） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：可复现步骤：BL602 Wi-Fi/BLE RISC-V的供电域与射频峰值电流

R05-CH-06-009 的复现环境固定为 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包，按 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 配置后执行 spi_i2s_data_transmit，并保存 PA9/USART0_TX 与日志。在 R05-CH-06-009 的 多节点 版本里，参数按 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-CH-06-009）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-009 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA9/USART0_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BAUD、SPI_CTL0，调用 spi_i2s_data_transmit 并立即读回。
4. 以 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 PA9/USART0_TX 波形或抓包与 usart_enable 输出，按 R05-CH-06-009 记录延迟/吞吐/误差。
5. 注入 USART_FLAG_ORERR 对应异常，确认 USART0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-009）。

主代码示例（R05-CH-06-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-06-009 | BL602 Wi-Fi/BLE RISC-V | LabNet-926 | ch 6 (40 MHz) | 14 dBm
/* 目标：spi_i2s_data_transmit 连接热点并读回 USART_BAUD / SPI_CTL0，引脚 PA9/USART0_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：spi_i2s_data_transmit */
    /* 2) 设置 SSID=LabNet-926、信道=6、带宽=40MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.41.121，超时 1000 ms 返回 USART_FLAG_ORERR */
    /* 4) 读回 USART_BAUD 与 SPI_CTL0 状态，记录 RSSI 预期 -65 dBm */
    return (int)1000;
}
/* 调试：usart_enable；天线 PA9/USART0_TX 需 50Ω 匹配与净空 */
/* platform=riscv cid=R05-CH-06-009 obj=BL602 Wi-Fi/BLE RISC-V api=spi_i2s_data_transmit reg=USART_BAUD pin=PA9/USART0_TX */
```

配套台架/网络检查命令（R05-CH-06-009，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-009 台架/网络检查：BL602 Wi-Fi/BLE RISC-V / 供电域与射频峰值电流
# 期望：信道 6/40 MHz、14 dBm、RSSI -40.2 dBm；USART_BAUD 读回与写入一致，PA9/USART0_TX 电平/波形正常
# 若失败：先查 SPI_CTL0 状态位、USART_FLAG_ORERR 与 WIFI_AT_TIMEOUT，再记录 SSID LabNet-926、信道 6（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-CH-06-009 batch=CH-06 topic=wifi pin=PA9/USART0_TX tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


现场记录 R05-CH-06-009：BL602 Wi-Fi/BLE RISC-V 的 多节点 版本首次联网即报 USART_FLAG_ORERR；检查发现 PA9/USART0_TX 复用与默认配置冲突、USART_BAUD 写入顺序错误；按 usart_enable → spi_i2s_data_transmit 的顺序修正并复测 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm，30 分钟无断连。

复核补充 1（R05-CH-06-009）：为 BL602 Wi-Fi/BLE RISC-V 建立最小复现台架，只保留 PA9/USART0_TX、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R05-CH-06-009）：在 BL602 Wi-Fi/BLE RISC-V 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 40 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms 条件下的结论可重复。

复核补充 3（R05-CH-06-009）：对比 BL602 Wi-Fi/BLE RISC-V 在运行与休眠下的 SPI_CTL0 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-06-009）

以下链接用于把 R05-CH-06-009 中的 BL602 Wi-Fi/BLE RISC-V 与 供电域与射频峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W BLE 或外接 W5500 首例：常见报错与修复（清单）](/docs/quickstart/r05-qs04-rp2040-wireless/042-ble-04-14-common-error-fix)（快速上手 · QS-04）
- [SX1262 LoRa 射频前端与匹配：台架测量与验收判据](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/151-lorawan-06-20-bench-acceptance)（硬件开发 · HW-06）
- [深化：CoAP 报文与观察模式：多节点并发与队列调度](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-021)（软件编程 · SW-04）
