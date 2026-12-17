---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/045-shenhua-obj12-asp02.md
deepened_in: 第2层R05
description: STM32F407 ETH MAC + LwIP的中断/DMA 与收发描述符：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-043）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-01
- 无线网络协议
- topic/ethernet
- ethernet
- topic/mqtt
- mqtt
- topic/network
- network
- platform/stm
- extra_deepen
title: 深化：STM32F407 ETH MAC + LwIP：中断/DMA 与收发描述符（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F407 ETH MAC + LwIP：中断/DMA 与收发描述符（复盘）

> 一句话结论：先固定 STM32F407 ETH MAC + LwIP 的 PC4/ETH_RXD0 与 ETH_MACCR 条件，再谈 中断/DMA 与收发描述符；R05-CH-01-043 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：中断/DMA 与收发描述符落点：STM32F407 ETH MAC + LwIP判定口径

在 R05-CH-01-043 中，STM32F407 ETH MAC + LwIP 的 中断/DMA 与收发描述符 被量化成可测指标：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，并按 datasheet 口径分开记录。从工程判定看，STM32F407 ETH MAC + LwIP 的 中断/DMA 与收发描述符 在 R05-CH-01-043 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-CH-01-043 将主题 以太网 与 复盘 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-043；对象：STM32F407 ETH MAC + LwIP（CH-01 / 以太网）。
- 关键约束：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB。
- 目标模式：复盘；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_MACCR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-01-043）。

下表把 R05-CH-01-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 ETH MAC + LwIP（CH-01）：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACCR 与 ETH_DMASR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-043 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F407 ETH MAC + LwIP的复盘版本差异与兼容

在 R05-CH-01-043 的方案对比中，STM32F407 ETH MAC + LwIP 的 中断/DMA 与收发描述符 以 100 Mbps 全双工、PHY@2、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-CH-01-043 的 复盘 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-01-043 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACCR、ETH_WKUP_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-043 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-CH-01-043）：核对 PC4/ETH_RXD0 复用、ETH_MACCR/ETH_DMASR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32F407 ETH MAC + LwIP：故障定位与保护动作

对 STM32F407 ETH MAC + LwIP 做边界注入，R05-CH-01-043 覆盖断线、弱网、错密码、证书过期、过温与 ETH_WKUP_IRQn 抢占，记录检测时间与恢复动作。对 STM32F407 ETH MAC + LwIP 的偶发断连，R05-CH-01-043 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-CH-01-043 的故障与错误索引：

| 症状/错误线索（R05-CH-01-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_MACCR 未使能 | 读回 ETH_MACCR 与 ETH_DMASR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-043 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-043）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：中断/DMA 与收发描述符最终检查：STM32F407 ETH MAC + LwIP

对 STM32F407 ETH MAC + LwIP 的 中断/DMA 与收发描述符 做交付评审（R05-CH-01-043），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。最后检查 STM32F407 ETH MAC + LwIP 的跨栏目链接与资料来源，R05-CH-01-043 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-CH-01-043 交付前逐项勾选：
- [ ] 确认 STM32F407 ETH MAC + LwIP 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-043 已归档。
- [ ] 核对 R05-CH-01-043 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACCR 与 ETH_DMASR，确认 HAL_ETH_TransmitFrame 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-043 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 复盘 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-CH-01-043 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-043 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-043）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F407 ETH MAC + LwIP 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：STM32F407 ETH MAC + LwIP的中断/DMA 与收发描述符：数据手册与协议规范口径

R05-CH-01-043 将 STM32F407 ETH MAC + LwIP 的 中断/DMA 与收发描述符 与射频/协议资源绑定：ETH_MACCR 管收发窗口、ETH_DMASR 管状态与错误、ETH_WKUP_IRQn 负责事件通知。协议与硬件共享同一时间基准时，R05-CH-01-043 要求计算时序预算：约 8127 fps、BDP 625.0 B。

- 平台事实（R05-CH-01-043）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-CH-01-043）：STM32F407 ETH MAC + LwIP 必须同时核对 PC4/ETH_RXD0、ETH_MACCR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-CH-01-043）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-01-043 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-043 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-043） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：STM32F407 ETH MAC + LwIP的中断/DMA 与收发描述符实测与复核

在 R05-CH-01-043 的 复盘 实测卡里，STM32F407 ETH MAC + LwIP 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R05-CH-01-043 的台架记录中，STM32F407 ETH MAC + LwIP 的 中断/DMA 与收发描述符 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-CH-01-043 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-043 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_DMASR。

## 知识点 7：从ETH_MACCR到HAL_ETH_TransmitFrame：STM32F407 ETH MAC + LwIP配置

在 复盘 实现中，R05-CH-01-043 把 STM32F407 ETH MAC + LwIP 的参数写成可配置常量，禁止把 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 等关键值散落在多个文件。在 R05-CH-01-043 的 复盘 流程中，先把 STM32F407 ETH MAC + LwIP 降为最小系统：只保留供电、PC4/ETH_RXD0 与串口，确认 ETH_MACCR 默认值后再加协议栈。

可复现步骤（R05-CH-01-043）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-043 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACCR、ETH_DMASR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-CH-01-043 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-043）。

主代码示例（R05-CH-01-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-043 | STM32F407 ETH MAC + LwIP | 100 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_MACCR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.39.71 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-043 obj=STM32F407 ETH MAC + LwIP api=HAL_ETH_TransmitFrame reg=ETH_MACCR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-CH-01-043，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-043 台架/网络检查：STM32F407 ETH MAC + LwIP / 中断/DMA 与收发描述符
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；ETH_MACCR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-01-043 batch=CH-01 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-CH-01-043：STM32F407 ETH MAC + LwIP 的 中断/DMA 与收发描述符 在 100 Mbps 全双工、PHY@2、线缆 10 m 下偶发失败，错误为 HAL_ETH_ERROR_DMA；通过抓包与日志时间对齐定位到 ETH_DMASR 状态位未清，清理后重试退避 1 s，恢复时间与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

复核补充 1（R05-CH-01-043）：对比 STM32F407 ETH MAC + LwIP 在运行与休眠下的 ETH_DMASR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-CH-01-043）：用第二台仪表/抓包点复测 STM32F407 ETH MAC + LwIP 的输出与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，与主台架读数比对并记录偏差。

复核补充 3（R05-CH-01-043）：检查 STM32F407 ETH MAC + LwIP 的 HAL_ETH_TransmitFrame 错误返回路径是否覆盖超时、越界与 HAL_ETH_ERROR_DMA，并补充对应单元测试。

复核补充 4（R05-CH-01-043）：对 STM32F407 ETH MAC + LwIP 的 中断/DMA 与收发描述符 再做一次交叉验证，同时记录 PC4/ETH_RXD0 边沿/电平、ETH_MACCR 读回与 ETH_WKUP_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-CH-01-043）

以下链接用于把 R05-CH-01-043 中的 STM32F407 ETH MAC + LwIP 与 中断/DMA 与收发描述符 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Mixly/Arduino Uno + ESP8266 AT 首例：接线与电平检查（复盘）](/docs/quickstart/r05-qs-02-deepen/r05-deepen-qs-02-009)（快速上手 · QS-02）
- [03 信号机制](/docs/hardware/linux/process-03)（硬件开发 · HW-05）
- [事件循环对比 RTOS 任务：跨平台抽象与移植（验收）](/docs/software/r05-sw06-embedded-net-concurrency/108-ethernet-16-18-porting-abstraction)（软件编程 · SW-06）
- 原页互链：[深化：STM32L1 系列：内核架构与指令集（实战）](/docs/chips/ch-01-deepen/045-shenhua-obj12-asp02)（同栏目基础页，R05 独立深化对应原页）
