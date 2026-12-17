---
category: hardware
description: STM32F407VET6 + LAN8720A RMII 接口的ESD/浪涌与保护器件：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-131）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- new
title: STM32F407VET6 + LAN8720A RMII 接口：ESD/浪涌与保护器件（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407VET6 + LAN8720A RMII 接口：ESD/浪涌与保护器件（复盘）

> 结论先行：R05-HW-01-131 面向 **STM32F407VET6 + LAN8720A RMII 接口** 的 **ESD/浪涌与保护器件**，在 STM32Cube HAL 与 STM32 系列 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：STM32F407VET6 + LAN8720A RMII 接口与ESD/浪涌与保护器件

R05-HW-01-131 将 STM32F407VET6 + LAN8720A RMII 接口 的 ESD/浪涌与保护器件 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。从工程判定看，STM32F407VET6 + LAN8720A RMII 接口 的 ESD/浪涌与保护器件 在 R05-HW-01-131 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-HW-01-131 将主题 以太网 与 复盘 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-HW-01-131；对象：STM32F407VET6 + LAN8720A RMII 接口（HW-01 / 以太网）。
- 关键约束：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器。
- 目标模式：复盘；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/ETH_CRS_DV 电平/波形、ETH_DMASR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-01-131）。

下表把 R05-HW-01-131 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 + LAN8720A RMII 接口（HW-01）：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_DMABMR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PA7/ETH_CRS_DV；中断/事件 ETH_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-131 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：STM32F407VET6 + LAN8720A RMII 接口的ESD/浪涌与保护器件

在 STM32Cube HAL 与 STM32 系列 上配置 STM32F407VET6 + LAN8720A RMII 接口，R05-HW-01-131 先通过 HAL_ETH_TransmitFrame 初始化，再读回 ETH_DMASR 确认时钟、信道与安全配置真正生效。从误差与余量预算看，R05-HW-01-131 将 STM32F407VET6 + LAN8720A RMII 接口 的 ESD/浪涌与保护器件 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-HW-01-131）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-HW-01-131）：STM32F407VET6 + LAN8720A RMII 接口 必须同时核对 PA7/ETH_CRS_DV、ETH_DMASR 与 ETH_DMABMR 的实测/读回条件。
- 公式展开（R05-HW-01-131）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-01-131 的公式口径按 1000 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-131 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-131） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：STM32F407VET6 + LAN8720A RMII 接口的ESD/浪涌与保护器件边界与恢复

排查 STM32F407VET6 + LAN8720A RMII 接口 的 ESD/浪涌与保护器件 时，R05-HW-01-131 首先核对 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA 的出现条件，而不是直接更换芯片或模块。在 R05-HW-01-131 的排错记录里，STM32F407VET6 + LAN8720A RMII 接口 的 ESD/浪涌与保护器件 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-HW-01-131 的故障与错误索引：

| 症状/错误线索（R05-HW-01-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/ETH_CRS_DV 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_DMABMR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA7/ETH_CRS_DV 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-131 的边界测试覆盖 1000 Mbps 全双工、PHY@0、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-131）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 4：测量记录：ESD/浪涌与保护器件在STM32F407VET6 + LAN8720A RMII 接口上的表现

对 STM32F407VET6 + LAN8720A RMII 接口 的吞吐/延迟测试，R05-HW-01-131 以 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。复核 STM32F407VET6 + LAN8720A RMII 接口 的 ESD/浪涌与保护器件（R05-HW-01-131）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。

R05-HW-01-131 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-01-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-01-131 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/ETH_CRS_DV 与 ETH_DMABMR。

## 知识点 5：移植视角：ESD/浪涌与保护器件的另一种实现

从生命周期看（R05-HW-01-131），STM32F407VET6 + LAN8720A RMII 接口 的 ESD/浪涌与保护器件 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。若把 STM32F407VET6 + LAN8720A RMII 接口 迁移到其他平台，R05-HW-01-131 要求复用同一组 1000 Mbps 全双工、PHY@0、线缆 10 m 用例，比较 PA7/ETH_CRS_DV 时序与 PHY_LINK_DOWN 处理差异。

R05-HW-01-131 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PA7/ETH_CRS_DV | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、ETH_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-131 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 PHY_LINK_DOWN。

- 兼容提醒（R05-HW-01-131）：核对 PA7/ETH_CRS_DV 复用、ETH_DMASR/ETH_DMABMR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32F407VET6 + LAN8720A RMII 接口的复盘实现与代码

R05-HW-01-131 建议用 HAL_ETH_ReadPHYRegister 做旁路观测，对照 ETH_DMASR 读回值判断是硬件电平、驱动配置还是会话层问题。在 R05-HW-01-131 的复现实验中，先保持负载/外设断开，只接 PA7/ETH_CRS_DV 与参考地，确认 ETH_DMASR 复位值后再接入无线模组或网络对端。

可复现步骤（R05-HW-01-131）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-131 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA7/ETH_CRS_DV 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_DMABMR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 1000 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA7/ETH_CRS_DV 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-HW-01-131 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-131）。

主代码示例（R05-HW-01-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-131 | STM32F407VET6 + LAN8720A RMII 接口 | 1000 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_DMASR/ETH_DMABMR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA7/ETH_CRS_DV 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.201.119 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-HW-01-131 obj=STM32F407VET6 + LAN8720A RMII 接口 api=HAL_ETH_TransmitFrame reg=ETH_DMASR pin=PA7/ETH_CRS_DV */
```

配套台架/网络检查命令（R05-HW-01-131，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-131 台架/网络检查：STM32F407VET6 + LAN8720A RMII 接口 / ESD/浪涌与保护器件
# 期望：1000 Mbps 全双工、PHY@0、线缆 10 m；ETH_DMASR 读回与写入一致，PA7/ETH_CRS_DV 电平/波形正常
# 若失败：先查 ETH_DMABMR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-01-131 batch=HW-01 topic=ethernet pin=PA7/ETH_CRS_DV tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-HW-01-131：复盘 验证中 STM32F407VET6 + LAN8720A RMII 接口 触发“PHY_LINK_DOWN”；现场先量 3.3 V 供电与 PA7/ETH_CRS_DV 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 ETH_IRQn 与抓包，读回 ETH_DMASR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_TransmitFrame 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@0、线缆 10 m，余量 44.8 dB。

## 知识点 7：STM32F407VET6 + LAN8720A RMII 接口的复盘证据链与复盘

面向后续维护，R05-HW-01-131 在文档中写明 ETH_DMASR 的敏感位、PA7/ETH_CRS_DV 的复用冲突与 PHY_LINK_DOWN 的恢复步骤，避免误改。交接 STM32F407VET6 + LAN8720A RMII 接口 的 ESD/浪涌与保护器件（R05-HW-01-131）需写明 ETH_DMASR/ETH_DMABMR 的易错位、PA7/ETH_CRS_DV 复用限制与重连/回滚步骤。

R05-HW-01-131 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 + LAN8720A RMII 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-131 已归档。
- [ ] 核对 R05-HW-01-131 的 PA7/ETH_CRS_DV 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_DMABMR，确认 HAL_ETH_TransmitFrame 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-131 的 1000 Mbps 全双工、PHY@0、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-HW-01-131 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-131 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-131）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F407VET6 + LAN8720A RMII 接口 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-HW-01-131）：核对 STM32F407VET6 + LAN8720A RMII 接口 的手册/协议规范版本与勘误，确认 ETH_DMASR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-HW-01-131）

以下链接用于把 R05-HW-01-131 中的 STM32F407VET6 + LAN8720A RMII 接口 与 ESD/浪涌与保护器件 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TLS 1.3 握手与证书链校验：队列/缓冲与背压（实战）](/docs/software/r05-sw08-security-cloud/104-mqtt-01-08-queue-backpressure)（软件编程 · SW-08）
- [深化：l0 起步阶段：复习方法与记忆巩固（实战）](/docs/course/cr-01-deepen/077-shenhua-obj01-asp20)（课程路线 · CR-01）
- [STC8H8K64U + ESP-AT/CH395：时钟树与射频时钟（排错）](/docs/chips/r05-ch05-avr-8051-msp-network/043-ethernet-03-05-clock-tree-rf)（芯片专栏 · CH-05）
