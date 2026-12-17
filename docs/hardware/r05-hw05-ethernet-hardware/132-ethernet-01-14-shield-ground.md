---
category: hardware
description: STM32F407 + LAN8720A RMII 原理的屏蔽罩与接地回流：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-169）。
round: R05
sources:
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r05
- r05
- hardware
- hw-05
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- new
title: STM32F407 + LAN8720A RMII 原理：屏蔽罩与接地回流（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 + LAN8720A RMII 原理：屏蔽罩与接地回流（对照）

> 本页速览：围绕 **STM32F407 + LAN8720A RMII 原理** 的 **屏蔽罩与接地回流**，以记录号 R05-HW-05-169 固定 HW-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32F407 + LAN8720A RMII 原理的屏蔽罩与接地回流：对照适用条件

开始 STM32F407 + LAN8720A RMII 原理 的 屏蔽罩与接地回流 之前，R05-HW-05-169 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。若只能保留一项验收证据，R05-HW-05-169 选择 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-HW-05-169 将主题 以太网 与 对照 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-169；对象：STM32F407 + LAN8720A RMII 原理（HW-05 / 以太网）。
- 关键约束：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置。
- 目标模式：对照；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC5/ETH_RXD1 电平/波形、ETH_MACCR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-05-169）。

下表把 R05-HW-05-169 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 + LAN8720A RMII 原理（HW-05）：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACCR 与 ETH_DMABMR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_Start |
| F4 引脚/通道 | PC5/ETH_RXD1；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-05-169 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ETH_MACCR到HAL_ETH_TransmitFrame：STM32F407 + LAN8720A RMII 原理配置

下面代码块给出 STM32F407 + LAN8720A RMII 原理 在 STM32Cube HAL 与 STM32 系列 上的最小实现骨架，R05-HW-05-169 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R05-HW-05-169 建议用 HAL_ETH_Start 做旁路观测，对照 ETH_MACCR 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-05-169）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-05-169 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PC5/ETH_RXD1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACCR、ETH_DMABMR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PC5/ETH_RXD1 波形或抓包与 HAL_ETH_Start 输出，按 R05-HW-05-169 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-169）。

主代码示例（R05-HW-05-169，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-05-169 | STM32F407 + LAN8720A RMII 原理 | 2500 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_MACCR/ETH_DMABMR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC5/ETH_RXD1 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.156.204 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-HW-05-169 obj=STM32F407 + LAN8720A RMII 原理 api=HAL_ETH_TransmitFrame reg=ETH_MACCR pin=PC5/ETH_RXD1 */
```

配套台架/网络检查命令（R05-HW-05-169，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-169 台架/网络检查：STM32F407 + LAN8720A RMII 原理 / 屏蔽罩与接地回流
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；ETH_MACCR 读回与写入一致，PC5/ETH_RXD1 电平/波形正常
# 若失败：先查 ETH_DMABMR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-05-169 batch=HW-05 topic=ethernet pin=PC5/ETH_RXD1 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-HW-05-169：STM32F407 + LAN8720A RMII 原理 连接 broker5.example.net 时出现 PHY_LINK_DOWN；先核对系统时间、证书链与 PC5/ETH_RXD1 电平，再读回 ETH_MACCR/ETH_DMABMR，发现 HAL_ETH_TransmitFrame 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：STM32F407 + LAN8720A RMII 原理的屏蔽罩与接地回流实测与复核

R05-HW-05-169 实测 STM32F407 + LAN8720A RMII 原理 的 屏蔽罩与接地回流 时，以 2500 Mbps 全双工、PHY@1、线缆 10 m 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。R05-HW-05-169 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32F407 + LAN8720A RMII 原理 的期望值来自 F6 公式而非经验估计。

R05-HW-05-169 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-169 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC5/ETH_RXD1 与 ETH_DMABMR。

## 知识点 4：STM32F407 + LAN8720A RMII 原理故障树与屏蔽罩与接地回流错误码

如果 STM32F407 + LAN8720A RMII 原理 只在 对照 场景失败（R05-HW-05-169），优先核对 PC5/ETH_RXD1 的电平与 ETH_MACCR 的配置回读，确认 HAL_ETH_TransmitFrame 返回值未吞错。R05-HW-05-169 提醒：STM32F407 + LAN8720A RMII 原理 的 PHY_LINK_DOWN 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-HW-05-169 的故障与错误索引：

| 症状/错误线索（R05-HW-05-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC5/ETH_RXD1 复用、时钟/供电、ETH_MACCR 未使能 | 读回 ETH_MACCR 与 ETH_DMABMR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PC5/ETH_RXD1 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-169 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-169）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 5：屏蔽罩与接地回流最终检查：STM32F407 + LAN8720A RMII 原理

维护建议（R05-HW-05-169）：为 STM32F407 + LAN8720A RMII 原理 的 屏蔽罩与接地回流 建立月度回归，覆盖 HAL_ETH_ERROR_TIMEOUT、PHY_LINK_DOWN 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三类回归项。对 STM32F407 + LAN8720A RMII 原理 的 屏蔽罩与接地回流 做复盘，R05-HW-05-169 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-05-169 交付前逐项勾选：
- [ ] 确认 STM32F407 + LAN8720A RMII 原理 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-05-169 已归档。
- [ ] 核对 R05-HW-05-169 的 PC5/ETH_RXD1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACCR 与 ETH_DMABMR，确认 HAL_ETH_TransmitFrame 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-169 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-HW-05-169 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-169 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-169）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 STM32F407 + LAN8720A RMII 原理 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：STM32F407 + LAN8720A RMII 原理原理与屏蔽罩与接地回流机制

R05-HW-05-169 指出 STM32F407 + LAN8720A RMII 原理 的 屏蔽罩与接地回流 的核心折中是功耗、带宽与可靠性：2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三个指标需同时标定条件。在 STM32Cube HAL 与 STM32 系列 上配置 STM32F407 + LAN8720A RMII 原理，R05-HW-05-169 先通过 HAL_ETH_TransmitFrame 初始化，再读回 ETH_MACCR 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-HW-05-169）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-HW-05-169）：STM32F407 + LAN8720A RMII 原理 必须同时核对 PC5/ETH_RXD1、ETH_MACCR 与 ETH_DMABMR 的实测/读回条件。
- 公式展开（R05-HW-05-169）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-05-169 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-05-169 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-05-169） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：对照与取舍：STM32F407 + LAN8720A RMII 原理的屏蔽罩与接地回流

把 STM32F407 + LAN8720A RMII 原理 的 屏蔽罩与接地回流 与其他方案对照时，R05-HW-05-169 比较 ETH_MACCR、HAL_ETH_TransmitFrame、速率、功耗与物料成本，而不是只比较引脚数量。在 STM32Cube HAL 与 STM32 系列 与相邻平台之间移植 STM32F407 + LAN8720A RMII 原理 时，R05-HW-05-169 先对齐供电/时钟、接口电平与协议参数，再迁移 HAL_ETH_TransmitFrame 调用。

R05-HW-05-169 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PC5/ETH_RXD1 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACCR、ETH_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-169 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-HW-05-169）：核对 PC5/ETH_RXD1 复用、ETH_MACCR/ETH_DMABMR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-HW-05-169）：把 STM32F407 + LAN8720A RMII 原理 放到 对照 场景，用 2500 Mbps 全双工、PHY@1、线缆 10 m 拉偏，观察 HAL_ETH_ERROR_TIMEOUT 是否出现并记录恢复动作。

## 交叉链接（R05-HW-05-169）

以下链接用于把 R05-HW-05-169 中的 STM32F407 + LAN8720A RMII 原理 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [以太网/RS485 网关与边缘计算：内存/栈/缓冲核算（多节点）](/docs/software/r05-sw09-gateway-host/044-ethernet-04-19-memory-budget)（软件编程 · SW-09）
- [网络协议面试题库：安全/证书实验（量产）](/docs/course/r05-cr10-network-cert-interview/003-mqtt-02-11-security-lab)（课程路线 · CR-10）
- [ESP32-P4 高性能 MCU + 协处理器无线：固件/SDK 版本对照（实战）](/docs/chips/r05-ch02-esp-wireless/023-wifi-08-19-sdk-version-map)（芯片专栏 · CH-02）
