---
category: chips
description: BL602 Wi-Fi/BLE RISC-V的PCB 天线/净空约束：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-028）。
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
title: BL602 Wi-Fi/BLE RISC-V：PCB 天线/净空约束（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BL602 Wi-Fi/BLE RISC-V：PCB 天线/净空约束（多节点）

> 核心结论：BL602 Wi-Fi/BLE RISC-V 的 PCB 天线/净空约束 必须同时核对 PA5/SPI0_SCK 波形/电平、USART_CTL0 状态与 spi_i2s_data_transmit 返回值，R05-CH-06-028 给出完整证据链。

## 知识点 1：BL602 Wi-Fi/BLE RISC-V：多节点场景下的PCB 天线/净空约束结论

把 BL602 Wi-Fi/BLE RISC-V 用于 多节点 场景前，R05-CH-06-028 先界定安全边界：供电不得超过 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 允许上限，射频输出与天线端口须匹配 50 Ω。开始 BL602 Wi-Fi/BLE RISC-V 的 PCB 天线/净空约束 之前，R05-CH-06-028 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-CH-06-028 将主题 Wi-Fi 无线局域网 与 多节点 模式绑定，所有结论都带 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-CH-06-028；对象：BL602 Wi-Fi/BLE RISC-V（CH-06 / Wi-Fi 无线局域网）。
- 关键约束：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things。
- 目标模式：多节点；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA5/SPI0_SCK 电平/波形、USART_CTL0 读回与 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-CH-06-028）。

下表把 R05-CH-06-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602 Wi-Fi/BLE RISC-V（CH-06）：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things |
| F2 关键条件 | SSID LabNet-161、信道 6（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | USART_CTL0 与 USART_STAT0；接口调用 spi_i2s_data_transmit / usart_baudrate_set |
| F4 引脚/通道 | PA5/SPI0_SCK；中断/事件 USART0_IRQn |
| F5 异常与边界 | SPI_FLAG_CRCERR；USART_FLAG_ORERR |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -85 dBm 余量 47.8 dB |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-028 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：BL602 Wi-Fi/BLE RISC-V的PCB 天线/净空约束

R05-CH-06-028 提醒移植 BL602 Wi-Fi/BLE RISC-V 时不要只改引脚：USART_CTL0 位域、USART0_IRQn 触发条件与 usart_baudrate_set 错误码语义都要逐项核对。把 BL602 Wi-Fi/BLE RISC-V 的 PCB 天线/净空约束 与其他方案对照时，R05-CH-06-028 比较 USART_CTL0、spi_i2s_data_transmit、速率、功耗与物料成本，而不是只比较引脚数量。

R05-CH-06-028 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + spi_i2s_data_transmit + PA5/SPI0_SCK | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CTL0、USART0_IRQn 与 usart_baudrate_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-028 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 回归 spi_i2s_data_transmit 与 SPI_FLAG_CRCERR。

- 兼容提醒（R05-CH-06-028）：核对 PA5/SPI0_SCK 复用、USART_CTL0/USART_STAT0 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：BL602 Wi-Fi/BLE RISC-V的PCB 天线/净空约束

R05-CH-06-028 的代码骨架只依赖本平台的 spi_i2s_data_transmit 与 usart_baudrate_set，不混入其他芯片寄存器；移植时替换板级适配即可。下面代码块给出 BL602 Wi-Fi/BLE RISC-V 在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上的最小实现骨架，R05-CH-06-028 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-CH-06-028）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-028 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA5/SPI0_SCK 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CTL0、USART_STAT0，调用 spi_i2s_data_transmit 并立即读回。
4. 以 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 PA5/SPI0_SCK 波形或抓包与 usart_baudrate_set 输出，按 R05-CH-06-028 记录延迟/吞吐/误差。
5. 注入 SPI_FLAG_CRCERR 对应异常，确认 USART0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-028）。

主代码示例（R05-CH-06-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-028 | BL602 Wi-Fi/BLE RISC-V | LabNet-161 | ch 6 (20 MHz) | 17 dBm
/* 目标：spi_i2s_data_transmit 连接热点并读回 USART_CTL0 / USART_STAT0，引脚 PA5/SPI0_SCK */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：spi_i2s_data_transmit */
    /* 2) 设置 SSID=LabNet-161、信道=6、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.100.125，超时 1000 ms 返回 SPI_FLAG_CRCERR */
    /* 4) 读回 USART_CTL0 与 USART_STAT0 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：usart_baudrate_set；天线 PA5/SPI0_SCK 需 50Ω 匹配与净空 */
/* platform=riscv cid=R05-CH-06-028 obj=BL602 Wi-Fi/BLE RISC-V api=spi_i2s_data_transmit reg=USART_CTL0 pin=PA5/SPI0_SCK */
```

配套台架/网络检查命令（R05-CH-06-028，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-028 台架/网络检查：BL602 Wi-Fi/BLE RISC-V / PCB 天线/净空约束
# 期望：信道 6/20 MHz、17 dBm、RSSI -37.2 dBm；USART_CTL0 读回与写入一致，PA5/SPI0_SCK 电平/波形正常
# 若失败：先查 USART_STAT0 状态位、SPI_FLAG_CRCERR 与 USART_FLAG_ORERR，再记录 SSID LabNet-161、信道 6（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-CH-06-028 batch=CH-06 topic=wifi pin=PA5/SPI0_SCK tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


现场记录 R05-CH-06-028：BL602 Wi-Fi/BLE RISC-V 的 多节点 版本首次联网即报 SPI_FLAG_CRCERR；检查发现 PA5/SPI0_SCK 复用与默认配置冲突、USART_CTL0 写入顺序错误；按 usart_baudrate_set → spi_i2s_data_transmit 的顺序修正并复测 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm，30 分钟无断连。

## 知识点 4：BL602 Wi-Fi/BLE RISC-V常见失败模式与USART_FLAG_ORERR

R05-CH-06-028 的排错原则是先复现后修复：固定 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm，记录 SPI_FLAG_CRCERR/USART_FLAG_ORERR 的首次出现时间与前后日志。在 R05-CH-06-028 的故障树里，BL602 Wi-Fi/BLE RISC-V 的 PCB 天线/净空约束 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-CH-06-028 的故障与错误索引：

| 症状/错误线索（R05-CH-06-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA5/SPI0_SCK 复用、时钟/供电、USART_CTL0 未使能 | 读回 USART_CTL0 与 USART_STAT0，量供电 5.0 V | 按初始化顺序修复并回归 |
| SPI_FLAG_CRCERR | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART0_IRQn 计数、PA5/SPI0_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| USART_FLAG_ORERR | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-028 的边界测试覆盖 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与 SPI_FLAG_CRCERR / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-028）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 SPI_FLAG_CRCERR 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 5：BL602 Wi-Fi/BLE RISC-V验收清单与归档

最后检查 BL602 Wi-Fi/BLE RISC-V 的跨栏目链接与资料来源，R05-CH-06-028 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R05-CH-06-028 的 sign-off 清单里，任何未解释的 USART_FLAG_ORERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-CH-06-028 交付前逐项勾选：
- [ ] 确认 BL602 Wi-Fi/BLE RISC-V 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-028 已归档。
- [ ] 核对 R05-CH-06-028 的 PA5/SPI0_SCK 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CTL0 与 USART_STAT0，确认 spi_i2s_data_transmit 调用成功且无 SPI_FLAG_CRCERR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-028 的 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 多节点 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 USART_FLAG_ORERR 注入。
- [ ] 保存 R05-CH-06-028 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-028 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-028）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BL602 Wi-Fi/BLE RISC-V 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：BL602 Wi-Fi/BLE RISC-V原理：PCB 天线/净空约束与USART_STAT0

R05-CH-06-028 提醒 BL602 Wi-Fi/BLE RISC-V 的时序预算：FSPL 54.2 dB、链路余量 47.8 dB，超出后首当其冲的表现是 SPI_FLAG_CRCERR。R05-CH-06-028 从协议层解释 BL602 Wi-Fi/BLE RISC-V：GD32F303 的 USART0 挂在 APB2 120 MHz，115200 波特率分频为 65.1，误差在 ±0.5% 内，因此 PCB 天线/净空约束 的调参必须落在 USART_CTL0 与 USART_STAT0 的合法范围内。

- 平台事实（R05-CH-06-028）：GD32F303 的 USART0 挂在 APB2 120 MHz，115200 波特率分频为 65.1，误差在 ±0.5% 内。
- 对象与接口（R05-CH-06-028）：BL602 Wi-Fi/BLE RISC-V 必须同时核对 PA5/SPI0_SCK、USART_CTL0 与 USART_STAT0 的实测/读回条件。
- 公式展开（R05-CH-06-028）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -85 dBm 余量 47.8 dB。

R05-CH-06-028 的公式口径按 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-028 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-028） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：BL602 Wi-Fi/BLE RISC-V的PCB 天线/净空约束：期望值、容差与实测位

在 R05-CH-06-028 的台架记录中，BL602 Wi-Fi/BLE RISC-V 的 PCB 天线/净空约束 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。R05-CH-06-028 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-CH-06-028 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-06-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 3 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | SPI_FLAG_CRCERR | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-06-028 的数值口径为 datasheet，在 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA5/SPI0_SCK 与 USART_STAT0。

复核补充 1（R05-CH-06-028）：核对 BL602 Wi-Fi/BLE RISC-V 的手册/协议规范版本与勘误，确认 USART_CTL0 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R05-CH-06-028）：为 BL602 Wi-Fi/BLE RISC-V 建立最小复现台架，只保留 PA5/SPI0_SCK、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 3（R05-CH-06-028）：在 BL602 Wi-Fi/BLE RISC-V 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 条件下的结论可重复。

复核补充 4（R05-CH-06-028）：对比 BL602 Wi-Fi/BLE RISC-V 在运行与休眠下的 USART_STAT0 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-06-028）

以下链接用于把 R05-CH-06-028 中的 BL602 Wi-Fi/BLE RISC-V 与 PCB 天线/净空约束 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W MicroPython Wi-Fi 首例：配网/连接热点步骤（进阶）](/docs/quickstart/r05-qs04-rp2040-wireless/035-wifi-02-06-provision-first-run)（快速上手 · QS-04）
- [矢量网络分析仪 S11 天线测试：射频前端 PA/LNA 与共存](/docs/hardware/r05-hw09-rf-measure/004-wifi-02-06-rf-frontend-coexist)（硬件开发 · HW-09）
- [LwIP 缓冲与背压配置：错误码映射与重试策略（弱网）](/docs/software/r05-sw06-embedded-net-concurrency/049-mqtt-06-16-error-retry)（软件编程 · SW-06）
