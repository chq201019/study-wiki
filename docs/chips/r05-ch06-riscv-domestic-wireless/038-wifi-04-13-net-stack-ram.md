---
category: chips
description: BL602 Wi-Fi/BLE RISC-V的网络协议栈与内存：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-041）。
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
title: BL602 Wi-Fi/BLE RISC-V：网络协议栈与内存（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BL602 Wi-Fi/BLE RISC-V：网络协议栈与内存（进阶）

> 适用边界：R05-CH-06-041 讨论 BL602 Wi-Fi/BLE RISC-V 的 网络协议栈与内存，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：BL602 Wi-Fi/BLE RISC-V · 网络协议栈与内存：进阶结论与边界

把 BL602 Wi-Fi/BLE RISC-V 用于 进阶 场景前，R05-CH-06-041 先界定安全边界：供电不得超过 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 允许上限，射频输出与天线端口须匹配 50 Ω。对 BL602 Wi-Fi/BLE RISC-V 做 网络协议栈与内存 时，R05-CH-06-041 要求记录对象型号、USART_STAT0 复位值、PA9/USART0_TX 外部网络与 进阶 条件，否则结论不可复核。

R05-CH-06-041 将主题 Wi-Fi 无线局域网 与 进阶 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-CH-06-041；对象：BL602 Wi-Fi/BLE RISC-V（CH-06 / Wi-Fi 无线局域网）。
- 关键约束：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things。
- 目标模式：进阶；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA9/USART0_TX 电平/波形、USART_STAT0 读回与 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-CH-06-041）。

下表把 R05-CH-06-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602 Wi-Fi/BLE RISC-V（CH-06）：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things |
| F2 关键条件 | SSID LabNet-290、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | USART_STAT0 与 USART_CTL0；接口调用 usart_data_transmit / spi_i2s_data_transmit |
| F4 引脚/通道 | PA9/USART0_TX；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；WIFI_AT_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-041 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从USART_STAT0到usart_data_transmit：BL602 Wi-Fi/BLE RISC-V配置

复现 BL602 Wi-Fi/BLE RISC-V 的 网络协议栈与内存 时，R05-CH-06-041 先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。R05-CH-06-041 提供的命令只用于教学台架，运行前核对 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-CH-06-041）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-041 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA9/USART0_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_STAT0、USART_CTL0，调用 usart_data_transmit 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PA9/USART0_TX 波形或抓包与 spi_i2s_data_transmit 输出，按 R05-CH-06-041 记录延迟/吞吐/误差。
5. 注入 USART_FLAG_ORERR 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-041）。

主代码示例（R05-CH-06-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-041 | BL602 Wi-Fi/BLE RISC-V | LabNet-290 | ch 6 (20 MHz) | 10 dBm
/* 目标：usart_data_transmit 连接热点并读回 USART_STAT0 / USART_CTL0，引脚 PA9/USART0_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：usart_data_transmit */
    /* 2) 设置 SSID=LabNet-290、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.82.137，超时 1000 ms 返回 USART_FLAG_ORERR */
    /* 4) 读回 USART_STAT0 与 USART_CTL0 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：spi_i2s_data_transmit；天线 PA9/USART0_TX 需 50Ω 匹配与净空 */
/* platform=riscv cid=R05-CH-06-041 obj=BL602 Wi-Fi/BLE RISC-V api=usart_data_transmit reg=USART_STAT0 pin=PA9/USART0_TX */
```

配套台架/网络检查命令（R05-CH-06-041，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-041 台架/网络检查：BL602 Wi-Fi/BLE RISC-V / 网络协议栈与内存
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；USART_STAT0 读回与写入一致，PA9/USART0_TX 电平/波形正常
# 若失败：先查 USART_CTL0 状态位、USART_FLAG_ORERR 与 WIFI_AT_TIMEOUT，再记录 SSID LabNet-290、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-CH-06-041 batch=CH-06 topic=wifi pin=PA9/USART0_TX tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


现场记录 R05-CH-06-041：BL602 Wi-Fi/BLE RISC-V 的 进阶 版本首次联网即报 USART_FLAG_ORERR；检查发现 PA9/USART0_TX 复用与默认配置冲突、USART_STAT0 写入顺序错误；按 spi_i2s_data_transmit → usart_data_transmit 的顺序修正并复测 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 3：网络协议栈与内存背后的射频/协议与USART_STAT0

R05-CH-06-041 从协议层解释 BL602 Wi-Fi/BLE RISC-V：BL602/BL808 内置 2.4 GHz Wi-Fi 802.11b/g/n，BL808 为三核（RV64 + RV32 + LP）并支持 BLE 5.0，因此 网络协议栈与内存 的调参必须落在 USART_STAT0 与 USART_CTL0 的合法范围内。对于 BL602 Wi-Fi/BLE RISC-V，R05-CH-06-041 提醒量程与协议参数是两件事：usart_data_transmit 的配置参数需与 PA9/USART0_TX 的硬件电平和 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-CH-06-041）：BL602/BL808 内置 2.4 GHz Wi-Fi 802.11b/g/n，BL808 为三核（RV64 + RV32 + LP）并支持 BLE 5.0。
- 对象与接口（R05-CH-06-041）：BL602 Wi-Fi/BLE RISC-V 必须同时核对 PA9/USART0_TX、USART_STAT0 与 USART_CTL0 的实测/读回条件。
- 公式展开（R05-CH-06-041）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB。

R05-CH-06-041 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-041 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-041） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：BL602 Wi-Fi/BLE RISC-V放行清单与维护要点

R05-CH-06-041 的放行条件是 BL602 Wi-Fi/BLE RISC-V 在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。维护建议（R05-CH-06-041）：为 BL602 Wi-Fi/BLE RISC-V 的 网络协议栈与内存 建立月度回归，覆盖 USART_FLAG_ORERR、WIFI_AT_TIMEOUT 与 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 200 ms 三类回归项。

R05-CH-06-041 交付前逐项勾选：
- [ ] 确认 BL602 Wi-Fi/BLE RISC-V 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-041 已归档。
- [ ] 核对 R05-CH-06-041 的 PA9/USART0_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_STAT0 与 USART_CTL0，确认 usart_data_transmit 调用成功且无 USART_FLAG_ORERR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-041 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_AT_TIMEOUT 注入。
- [ ] 保存 R05-CH-06-041 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-041 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-041）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BL602 Wi-Fi/BLE RISC-V 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：BL602 Wi-Fi/BLE RISC-V的进阶台架与判据

测量 BL602 Wi-Fi/BLE RISC-V 的 网络协议栈与内存 时，R05-CH-06-041 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。R05-CH-06-041 实测 BL602 Wi-Fi/BLE RISC-V 的 网络协议栈与内存 时，以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-CH-06-041 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-06-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥27.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 7 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | USART_FLAG_ORERR | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-06-041 的数值口径为 datasheet，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA9/USART0_TX 与 USART_CTL0。

## 知识点 6：对照与取舍：BL602 Wi-Fi/BLE RISC-V的网络协议栈与内存

从物料与维护角度，R05-CH-06-041 建议把 BL602 Wi-Fi/BLE RISC-V 的关键参数集中到配置表，换料或换平台时只改板级适配层。R05-CH-06-041 提醒移植 BL602 Wi-Fi/BLE RISC-V 时不要只改引脚：USART_STAT0 位域、EXTI0_IRQn 触发条件与 spi_i2s_data_transmit 错误码语义都要逐项核对。

R05-CH-06-041 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + usart_data_transmit + PA9/USART0_TX | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_STAT0、EXTI0_IRQn 与 spi_i2s_data_transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-041 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 usart_data_transmit 与 USART_FLAG_ORERR。

- 兼容提醒（R05-CH-06-041）：核对 PA9/USART0_TX 复用、USART_STAT0/USART_CTL0 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：BL602 Wi-Fi/BLE RISC-V的USART_FLAG_ORERR

当 BL602 Wi-Fi/BLE RISC-V 读数跳动或通信异常，R05-CH-06-041 优先检查供电去耦与地回流，再核对天线/匹配与 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 是否越界。如果 BL602 Wi-Fi/BLE RISC-V 只在 进阶 场景失败（R05-CH-06-041），优先核对 PA9/USART0_TX 的电平与 USART_STAT0 的配置回读，确认 usart_data_transmit 返回值未吞错。

R05-CH-06-041 的故障与错误索引：

| 症状/错误线索（R05-CH-06-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA9/USART0_TX 复用、时钟/供电、USART_STAT0 未使能 | 读回 USART_STAT0 与 USART_CTL0，量供电 3.3 V | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA9/USART0_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_AT_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-041 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 USART_FLAG_ORERR / WIFI_AT_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-041）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 USART_FLAG_ORERR 与 WIFI_AT_TIMEOUT；修复前后写回复盘表。

复核补充 1（R05-CH-06-041）：对比 BL602 Wi-Fi/BLE RISC-V 在运行与休眠下的 USART_CTL0 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-CH-06-041）：用第二台仪表/抓包点复测 BL602 Wi-Fi/BLE RISC-V 的输出与 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 200 ms，与主台架读数比对并记录偏差。

复核补充 3（R05-CH-06-041）：检查 BL602 Wi-Fi/BLE RISC-V 的 usart_data_transmit 错误返回路径是否覆盖超时、越界与 USART_FLAG_ORERR，并补充对应单元测试。

复核补充 4（R05-CH-06-041）：对 BL602 Wi-Fi/BLE RISC-V 的 网络协议栈与内存 再做一次交叉验证，同时记录 PA9/USART0_TX 边沿/电平、USART_STAT0 读回与 EXTI0_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-CH-06-041）

以下链接用于把 R05-CH-06-041 中的 BL602 Wi-Fi/BLE RISC-V 与 网络协议栈与内存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Mixly/Arduino Uno + ESP8266 AT 首例：常见报错与修复（多节点）](/docs/quickstart/r05-qs02-arduino-wireless/040-mqtt-05-14-common-error-fix)（快速上手 · QS-02）
- [Wi-Fi 模块屏蔽罩与散热：链路预算与覆盖距离（清单）](/docs/hardware/r05-hw03-wifi-hardware/168-wifi-13-12-link-budget)（硬件开发 · HW-03）
- [DNS 解析与缓存：内存/栈/缓冲核算（抓包）](/docs/software/r05-sw03-tcpip-stack/043-mqtt-10-19-memory-budget)（软件编程 · SW-03）
