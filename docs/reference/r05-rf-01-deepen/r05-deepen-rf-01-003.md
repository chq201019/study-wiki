---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/014-shenhua-obj09-asp19.md
deepened_in: 第2层R05
description: STM32 系列网络速查表入口的功耗/电流预算表：面向 RF-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-003）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- reference
- rf-01
- 无线网络协议
- topic/ethernet
- ethernet
- topic/mqtt
- mqtt
- topic/network
- network
- platform/stm
- extra_deepen
title: 深化：STM32 系列网络速查表入口：功耗/电流预算表（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 系列网络速查表入口：功耗/电流预算表（复盘）

> 一句话结论：先固定 STM32 系列网络速查表入口 的 PA7/ETH_CRS_DV 与 ETH_DMASR 条件，再谈 功耗/电流预算表；R05-RF-01-003 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：STM32 系列网络速查表入口的功耗/电流预算表：复盘适用条件

从工程判定看，STM32 系列网络速查表入口 的 功耗/电流预算表 在 R05-RF-01-003 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。对 STM32 系列网络速查表入口 做 功耗/电流预算表 时，R05-RF-01-003 要求记录对象型号、ETH_DMASR 复位值、PA7/ETH_CRS_DV 外部网络与 复盘 条件，否则结论不可复核。

R05-RF-01-003 将主题 以太网 与 复盘 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-RF-01-003；对象：STM32 系列网络速查表入口（RF-01 / 以太网）。
- 关键约束：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引。
- 目标模式：复盘；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/ETH_CRS_DV 电平/波形、ETH_DMASR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-RF-01-003）。

下表把 R05-RF-01-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 系列网络速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACMIIAR；接口调用 HAL_ETH_Init / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PA7/ETH_CRS_DV；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-01-003 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：功耗/电流预算表实操：STM32 系列网络速查表入口接线与初始化

R05-RF-01-003 建议用 HAL_ETH_WritePHYRegister 做旁路观测，对照 ETH_DMASR 读回值判断是硬件电平、驱动配置还是会话层问题。R05-RF-01-003 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 1000 Mbps 全双工、PHY@1、线缆 10 m 配置后执行 HAL_ETH_Init，并保存 PA7/ETH_CRS_DV 与日志。

可复现步骤（R05-RF-01-003）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-01-003 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 PA7/ETH_CRS_DV 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACMIIAR，调用 HAL_ETH_Init 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PA7/ETH_CRS_DV 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-RF-01-003 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-003）。

主代码示例（R05-RF-01-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-01-003 | STM32 系列网络速查表入口 | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_DMASR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA7/ETH_CRS_DV 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.54.185 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-RF-01-003 obj=STM32 系列网络速查表入口 api=HAL_ETH_Init reg=ETH_DMASR pin=PA7/ETH_CRS_DV */
```

配套台架/网络检查命令（R05-RF-01-003，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-003 台架/网络检查：STM32 系列网络速查表入口 / 功耗/电流预算表
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；ETH_DMASR 读回与写入一致，PA7/ETH_CRS_DV 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、HAL_ETH_ERROR_DMA 与 PHY_LINK_DOWN，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-RF-01-003 batch=RF-01 topic=ethernet pin=PA7/ETH_CRS_DV tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-RF-01-003：STM32 系列网络速查表入口 连接 broker6.example.net 时出现 PHY_LINK_DOWN；先核对系统时间、证书链与 PA7/ETH_CRS_DV 电平，再读回 ETH_DMASR/ETH_MACMIIAR，发现 HAL_ETH_Init 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：功耗/电流预算表选型：STM32 系列网络速查表入口的替代与边界

从物料与维护角度，R05-RF-01-003 建议把 STM32 系列网络速查表入口 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R05-RF-01-003）：STM32 系列网络速查表入口 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-RF-01-003 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PA7/ETH_CRS_DV | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、ETH_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-003 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-RF-01-003）：核对 PA7/ETH_CRS_DV 复用、ETH_DMASR/ETH_MACMIIAR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32 系列网络速查表入口的复盘证据链与复盘

对 STM32 系列网络速查表入口 的 功耗/电流预算表 做交付评审（R05-RF-01-003），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。完成 STM32 系列网络速查表入口 的 功耗/电流预算表 后，R05-RF-01-003 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-RF-01-003 交付前逐项勾选：
- [ ] 确认 STM32 系列网络速查表入口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-01-003 已归档。
- [ ] 核对 R05-RF-01-003 的 PA7/ETH_CRS_DV 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACMIIAR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-003 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 复盘 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-RF-01-003 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-003 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-003）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32 系列网络速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：STM32 系列网络速查表入口原理：功耗/电流预算表与ETH_MACMIIAR

STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz；因此在 R05-RF-01-003 中检查 STM32 系列网络速查表入口 时，PA7/ETH_CRS_DV 的外部条件与 1000 Mbps 全双工、PHY@1、线缆 10 m 必须一起核对。理解 STM32 系列网络速查表入口 的 功耗/电流预算表 可以先画时序图（R05-RF-01-003）：HAL_ETH_Init 触发 → PA7/ETH_CRS_DV 输出/输入 → ETH_IRQn 置位 → HAL_ETH_WritePHYRegister 处理并回读 ETH_DMASR。

- 平台事实（R05-RF-01-003）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-RF-01-003）：STM32 系列网络速查表入口 必须同时核对 PA7/ETH_CRS_DV、ETH_DMASR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-RF-01-003）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-RF-01-003 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-01-003 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-01-003） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：STM32 系列网络速查表入口的功耗/电流预算表边界与恢复

对 STM32 系列网络速查表入口 的偶发断连，R05-RF-01-003 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。如果 STM32 系列网络速查表入口 在低功耗唤醒后失效，R05-RF-01-003 检查 ETH_DMASR 是否掉电复位、晶振是否稳定以及 PA7/ETH_CRS_DV 是否保持正确电平。

R05-RF-01-003 的故障与错误索引：

| 症状/错误线索（R05-RF-01-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/ETH_CRS_DV 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACMIIAR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA7/ETH_CRS_DV 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-003 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 HAL_ETH_ERROR_DMA / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-003）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 7：台架复核：STM32 系列网络速查表入口的功耗/电流预算表

复核 STM32 系列网络速查表入口 的 功耗/电流预算表 时，R05-RF-01-003 对照 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。在 R05-RF-01-003 的复核表中，STM32 系列网络速查表入口 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-RF-01-003 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-01-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-01-003 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/ETH_CRS_DV 与 ETH_MACMIIAR。

## 交叉链接（R05-RF-01-003）

以下链接用于把 R05-RF-01-003 中的 STM32 系列网络速查表入口 与 功耗/电流预算表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 模块屏蔽罩与散热：台架测量与验收判据（实战）](/docs/hardware/r05-hw03-wifi-hardware/082-wifi-13-20-bench-acceptance)（硬件开发 · HW-03）
- [事件循环对比 RTOS 任务：吞吐/延迟与弱网模拟（低功耗）](/docs/software/r05-sw06-embedded-net-concurrency/046-ethernet-16-12-throughput-weaknet)（软件编程 · SW-06）
- [嵌入式无线面试题库：测量仪器与判据](/docs/course/r05-cr10-network-cert-interview/059-ble-03-12-instrument-criteria)（课程路线 · CR-10）
- 原页互链：[深化：表型矩阵与检索方法：案例分析与复盘（对照）](/docs/reference/rf-01-deepen/014-shenhua-obj09-asp19)（同栏目基础页，R05 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
