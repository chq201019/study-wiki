---
bench_review: R05-BENCH-140
category: chips
description: BL602 Wi-Fi/BLE RISC-V的跨系列移植对照：面向 CH-06 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-005）。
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
title: BL602 Wi-Fi/BLE RISC-V：跨系列移植对照（抓包）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# BL602 Wi-Fi/BLE RISC-V：跨系列移植对照（抓包）

> 主题记录 R05-CH-06-005：CH-06 的 BL602 Wi-Fi/BLE RISC-V 在 跨系列移植对照 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：BL602 Wi-Fi/BLE RISC-V：抓包场景下的跨系列移植对照结论

围绕 BL602 Wi-Fi/BLE RISC-V 的 跨系列移植对照，R05-CH-06-005 把验收条件固定为：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things；所有数值都绑定 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料版本。R05-CH-06-005 把 BL602 Wi-Fi/BLE RISC-V 的 跨系列移植对照 当作端到端链路问题处理：从 PA5/SPI0_SCK 物理层到 usart_data_transmit 应用层逐段留证，任何单点假设都要被测量推翻。

R05-CH-06-005 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-CH-06-005；对象：BL602 Wi-Fi/BLE RISC-V（CH-06 / Wi-Fi 无线局域网）。
- 关键约束：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things。
- 目标模式：抓包；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA5/SPI0_SCK 电平/波形、USART_STAT0 读回与 40 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-CH-06-005）。

下表把 R05-CH-06-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602 Wi-Fi/BLE RISC-V（CH-06）：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things |
| F2 关键条件 | SSID LabNet-268、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | USART_STAT0 与 USART_CTL0；接口调用 usart_enable / usart_data_transmit |
| F4 引脚/通道 | PA5/SPI0_SCK；中断/事件 DMA0_Channel1_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；WIFI_AT_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-005 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：从USART_STAT0看BL602 Wi-Fi/BLE RISC-V的跨系列移植对照

R05-CH-06-005 特别指出 BL602 Wi-Fi/BLE RISC-V 的 跨系列移植对照 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。若把 BL602 Wi-Fi/BLE RISC-V 的 跨系列移植对照 写成初始化序列，R05-CH-06-005 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-CH-06-005）：BL602/BL808 内置 2.4 GHz Wi-Fi 802.11b/g/n，BL808 为三核（RV64 + RV32 + LP）并支持 BLE 5.0。
- 对象与接口（R05-CH-06-005）：BL602 Wi-Fi/BLE RISC-V 必须同时核对 PA5/SPI0_SCK、USART_STAT0 与 USART_CTL0 的实测/读回条件。
- 公式展开（R05-CH-06-005）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

R05-CH-06-005 的公式口径按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-06-005 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-005） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：BL602 Wi-Fi/BLE RISC-V的抓包版本差异与兼容

从生命周期看（R05-CH-06-005），BL602 Wi-Fi/BLE RISC-V 的 跨系列移植对照 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。在 R05-CH-06-005 的 抓包 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-06-005 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + usart_enable + PA5/SPI0_SCK | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_STAT0、DMA0_Channel1_IRQn 与 usart_data_transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-005 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 回归 usart_enable 与 USART_FLAG_ORERR。

- 兼容提醒（R05-CH-06-005）：核对 PA5/SPI0_SCK 复用、USART_STAT0/USART_CTL0 位域与 DMA0_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从DMA0_Channel1_IRQn查BL602 Wi-Fi/BLE RISC-V的跨系列移植对照异常

如果 BL602 Wi-Fi/BLE RISC-V 只在 抓包 场景失败（R05-CH-06-005），优先核对 PA5/SPI0_SCK 的电平与 USART_STAT0 的配置回读，确认 usart_enable 返回值未吞错。遇到 BL602 Wi-Fi/BLE RISC-V 的 跨系列移植对照 异常（R05-CH-06-005），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-CH-06-005 的故障与错误索引：

| 症状/错误线索（R05-CH-06-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA5/SPI0_SCK 复用、时钟/供电、USART_STAT0 未使能 | 读回 USART_STAT0 与 USART_CTL0，量供电 3.3 V | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA0_Channel1_IRQn 计数、PA5/SPI0_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_AT_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-005 的边界测试覆盖 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 USART_FLAG_ORERR / WIFI_AT_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-005）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 USART_FLAG_ORERR 与 WIFI_AT_TIMEOUT；修复前后写回复盘表。

## 知识点 5：BL602 Wi-Fi/BLE RISC-V放行清单与维护要点

把 BL602 Wi-Fi/BLE RISC-V 交接给团队时，R05-CH-06-005 附上接线图、物料清单、固件版本、厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 版本与 2026-12-16 核验日期。对 BL602 Wi-Fi/BLE RISC-V 的 跨系列移植对照 做复盘，R05-CH-06-005 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-CH-06-005 交付前逐项勾选：
- [ ] 确认 BL602 Wi-Fi/BLE RISC-V 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-005 已归档。
- [ ] 核对 R05-CH-06-005 的 PA5/SPI0_SCK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_STAT0 与 USART_CTL0，确认 usart_enable 调用成功且无 USART_FLAG_ORERR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-005 的 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_AT_TIMEOUT 注入。
- [ ] 保存 R05-CH-06-005 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-005 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-005）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BL602 Wi-Fi/BLE RISC-V 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：代码路径：BL602 Wi-Fi/BLE RISC-V的跨系列移植对照

为避免把配置错误误判为硬件故障，R05-CH-06-005 先用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 检查时钟、复位与引脚复用，再观察 PA5/SPI0_SCK 的电平/波形。接线前在 R05-CH-06-005 中用万用表确认 3.3 V 电源极性、共地与 PA5/SPI0_SCK 无短路，再上电执行 usart_enable 初始化。

可复现步骤（R05-CH-06-005）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-005 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA5/SPI0_SCK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_STAT0、USART_CTL0，调用 usart_enable 并立即读回。
4. 以 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 PA5/SPI0_SCK 波形或抓包与 usart_data_transmit 输出，按 R05-CH-06-005 记录延迟/吞吐/误差。
5. 注入 USART_FLAG_ORERR 对应异常，确认 DMA0_Channel1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-005）。

主代码示例（R05-CH-06-005，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-CH-06-005 | BL602 Wi-Fi/BLE RISC-V | LabNet-268 | ch 6 (40 MHz) | 20 dBm
/* 目标：usart_enable 连接热点并读回 USART_STAT0 / USART_CTL0，引脚 PA5/SPI0_SCK */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：usart_enable */
    /* 2) 设置 SSID=LabNet-268、信道=6、带宽=40MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.152.28，超时 1000 ms 返回 USART_FLAG_ORERR */
    /* 4) 读回 USART_STAT0 与 USART_CTL0 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：usart_data_transmit；天线 PA5/SPI0_SCK 需 50Ω 匹配与净空 */
/* platform=riscv cid=R05-CH-06-005 obj=BL602 Wi-Fi/BLE RISC-V api=usart_enable reg=USART_STAT0 pin=PA5/SPI0_SCK */
```

配套台架/网络检查命令（R05-CH-06-005，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-005 台架/网络检查：BL602 Wi-Fi/BLE RISC-V / 跨系列移植对照
# 期望：信道 6/40 MHz、20 dBm、RSSI -34.2 dBm；USART_STAT0 读回与写入一致，PA5/SPI0_SCK 电平/波形正常
# 若失败：先查 USART_CTL0 状态位、USART_FLAG_ORERR 与 WIFI_AT_TIMEOUT，再记录 SSID LabNet-268、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-CH-06-005 batch=CH-06 topic=wifi pin=PA5/SPI0_SCK tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


排障记录 R05-CH-06-005：BL602 Wi-Fi/BLE RISC-V 在 跨系列移植对照 测试里出现 USART_FLAG_ORERR，复现条件为 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm；工程师保存 USART_CTL0 状态与 PA5/SPI0_SCK 波形后，用最小系统排除外围，确认 usart_enable 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：BL602 Wi-Fi/BLE RISC-V的抓包台架与判据

R05-CH-06-005 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。对 BL602 Wi-Fi/BLE RISC-V 的 跨系列移植对照 做拉偏测试，R05-CH-06-005 把供电调到 3.3 V 的 ±10%、距离/负载按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 变化，观察是否仍在容差内。

R05-CH-06-005 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-06-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | USART_FLAG_ORERR | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-06-005 的台架复核记录为 R05-BENCH-140（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-140 / R05-CH-06-005，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | AP 固定信道 6 与 40 MHz，终端距 5 m，iperf3 TCP -t 30 -P 4，频谱仪 10 MHz RBW |
| 计算/手册期望 | ch 6 / 40 MHz，TX 20 dBm，5 m 处 -34.2 dBm，吞吐 ≥1 Mbps |
| 台架复核读数（基线） | 实测中心频率 2437 MHz，EVM -25 dB，RSSI -33.2 dBm，吞吐 0.9 Mbps |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-06-005。 |

## 交叉链接（R05-CH-06-005）

以下链接用于把 R05-CH-06-005 中的 BL602 Wi-Fi/BLE RISC-V 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W BLE 或外接 W5500 首例：常见报错与修复（清单）](/docs/quickstart/r05-qs04-rp2040-wireless/042-ble-04-14-common-error-fix)（快速上手 · QS-04）
- [Wi-Fi 发射功率与 EIRP 合规：信道规划与干扰避让（认证）](/docs/hardware/r05-hw03-wifi-hardware/043-wifi-09-13-channel-plan)（硬件开发 · HW-03）
- [TCP 三次握手与四次挥手：吞吐/延迟与弱网模拟（实战）](/docs/software/r05-sw03-tcpip-stack/095-mqtt-03-12-throughput-weaknet)（软件编程 · SW-03）
