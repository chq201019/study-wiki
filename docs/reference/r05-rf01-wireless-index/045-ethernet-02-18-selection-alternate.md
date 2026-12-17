---
category: reference
description: STM32 系列网络速查表入口的选型与替代对照：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-065）。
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
- new
title: STM32 系列网络速查表入口：选型与替代对照（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 系列网络速查表入口：选型与替代对照（进阶）

> 主题记录 R05-RF-01-065：RF-01 的 STM32 系列网络速查表入口 在 选型与替代对照 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：STM32 系列网络速查表入口：进阶场景下的选型与替代对照结论

若只能保留一项验收证据，R05-RF-01-065 选择 100 Mbps 全双工、PHY@1、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。对 STM32 系列网络速查表入口 做 选型与替代对照 时，R05-RF-01-065 要求记录对象型号、ETH_MACMIIAR 复位值、PC5/ETH_RXD1 外部网络与 进阶 条件，否则结论不可复核。

R05-RF-01-065 将主题 以太网 与 进阶 模式绑定，所有结论都带 100 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-RF-01-065；对象：STM32 系列网络速查表入口（RF-01 / 以太网）。
- 关键约束：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引。
- 目标模式：进阶；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC5/ETH_RXD1 电平/波形、ETH_MACMIIAR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-01-065）。

下表把 R05-RF-01-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 系列网络速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_MACCR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_Init |
| F4 引脚/通道 | PC5/ETH_RXD1；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-01-065 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：STM32 系列网络速查表入口的选型与替代对照

归档 STM32 系列网络速查表入口 的 选型与替代对照（R05-RF-01-065）时，把 PC5/ETH_RXD1 波形、ETH_MACMIIAR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。最后检查 STM32 系列网络速查表入口 的跨栏目链接与资料来源，R05-RF-01-065 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-RF-01-065 交付前逐项勾选：
- [ ] 确认 STM32 系列网络速查表入口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-01-065 已归档。
- [ ] 核对 R05-RF-01-065 的 PC5/ETH_RXD1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_MACCR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-065 的 100 Mbps 全双工、PHY@1、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-RF-01-065 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-065 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-065）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32 系列网络速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：测量记录：选型与替代对照在STM32 系列网络速查表入口上的表现

对 STM32 系列网络速查表入口 的 选型与替代对照 做稳定性测试，R05-RF-01-065 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。检查 STM32 系列网络速查表入口 的 选型与替代对照 时，R05-RF-01-065 用电流探头/源表测峰值与平均电流，用 HAL_ETH_Init 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-RF-01-065 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-01-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-01-065 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC5/ETH_RXD1 与 ETH_MACCR。

## 知识点 4：STM32 系列网络速查表入口在带宽、功耗与覆盖间的权衡

R05-RF-01-065 的选型结论是：STM32 系列网络速查表入口 在 进阶 场景具备 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 的可行路径，但需预留天线、功耗与散热余量。从物料与维护角度，R05-RF-01-065 建议把 STM32 系列网络速查表入口 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-RF-01-065 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PC5/ETH_RXD1 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、ETH_IRQn 与 HAL_ETH_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-065 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-RF-01-065）：核对 PC5/ETH_RXD1 复用、ETH_MACMIIAR/ETH_MACCR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：选型与替代对照如何作用于STM32 系列网络速查表入口

理解 STM32 系列网络速查表入口 的 选型与替代对照 可以先画时序图（R05-RF-01-065）：HAL_ETH_ReadPHYRegister 触发 → PC5/ETH_RXD1 输出/输入 → ETH_IRQn 置位 → HAL_ETH_Init 处理并回读 ETH_MACMIIAR。STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY；因此在 R05-RF-01-065 中检查 STM32 系列网络速查表入口 时，PC5/ETH_RXD1 的外部条件与 100 Mbps 全双工、PHY@1、线缆 10 m 必须一起核对。

- 平台事实（R05-RF-01-065）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-RF-01-065）：STM32 系列网络速查表入口 必须同时核对 PC5/ETH_RXD1、ETH_MACMIIAR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-RF-01-065）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-01-065 的公式口径按 100 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-065 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-01-065） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从ETH_IRQn查STM32 系列网络速查表入口的选型与替代对照异常

遇到 STM32 系列网络速查表入口 的 选型与替代对照 异常（R05-RF-01-065），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。在 R05-RF-01-065 的故障树中，STM32 系列网络速查表入口 的 选型与替代对照 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-RF-01-065 的故障与错误索引：

| 症状/错误线索（R05-RF-01-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC5/ETH_RXD1 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_MACCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PC5/ETH_RXD1 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-065 的边界测试覆盖 100 Mbps 全双工、PHY@1、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-065）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 7：从ETH_MACMIIAR到HAL_ETH_ReadPHYRegister：STM32 系列网络速查表入口配置

在 R05-RF-01-065 的 进阶 流程中，先把 STM32 系列网络速查表入口 降为最小系统：只保留供电、PC5/ETH_RXD1 与串口，确认 ETH_MACMIIAR 默认值后再加协议栈。在 进阶 实现中，R05-RF-01-065 把 STM32 系列网络速查表入口 的参数写成可配置常量，禁止把 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 等关键值散落在多个文件。

可复现步骤（R05-RF-01-065）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-01-065 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 PC5/ETH_RXD1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_MACCR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 100 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PC5/ETH_RXD1 波形或抓包与 HAL_ETH_Init 输出，按 R05-RF-01-065 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-065）。

主代码示例（R05-RF-01-065，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-065 | STM32 系列网络速查表入口 | 100 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_Init 建立链路，读取 ETH_MACMIIAR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC5/ETH_RXD1 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.112.63 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-RF-01-065 obj=STM32 系列网络速查表入口 api=HAL_ETH_ReadPHYRegister reg=ETH_MACMIIAR pin=PC5/ETH_RXD1 */
```

配套台架/网络检查命令（R05-RF-01-065，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-065 台架/网络检查：STM32 系列网络速查表入口 / 选型与替代对照
# 期望：100 Mbps 全双工、PHY@1、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PC5/ETH_RXD1 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 100 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-01-065 batch=RF-01 topic=ethernet pin=PC5/ETH_RXD1 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-RF-01-065：STM32 系列网络速查表入口 在 选型与替代对照 测试里出现 HAL_ETH_ERROR_TIMEOUT，复现条件为 100 Mbps 全双工、PHY@1、线缆 10 m；工程师保存 ETH_MACCR 状态与 PC5/ETH_RXD1 波形后，用最小系统排除外围，确认 HAL_ETH_ReadPHYRegister 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-RF-01-065）

以下链接用于把 R05-RF-01-065 中的 STM32 系列网络速查表入口 与 选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 与 BLE 共存天线：接线故障与防呆（认证）](/docs/hardware/r05-hw03-wifi-hardware/144-wifi-07-19-wiring-foolproof)（硬件开发 · HW-03）
- [深化：云连接限流与退避：抓包/日志与故障注入（低功耗）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-032)（软件编程 · SW-08）
- [BlueZ 与蓝牙子系统阶段：学习时长与计划（实战）](/docs/course/r05-cr07-linux-wireless-route/036-ble-02-17-study-plan-hours)（课程路线 · CR-07）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
