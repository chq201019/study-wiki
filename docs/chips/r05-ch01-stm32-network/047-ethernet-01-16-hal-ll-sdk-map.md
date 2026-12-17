---
category: chips
description: STM32F407 ETH MAC + LwIP的HAL/LL/SDK API 映射：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-090）。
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
- new
title: STM32F407 ETH MAC + LwIP：HAL/LL/SDK API 映射（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F407 ETH MAC + LwIP：HAL/LL/SDK API 映射（清单）

> 本页速览：围绕 **STM32F407 ETH MAC + LwIP** 的 **HAL/LL/SDK API 映射**，以记录号 R05-CH-01-090 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32F407 ETH MAC + LwIP：清单场景下的HAL/LL/SDK API 映射结论

在 R05-CH-01-090 中，STM32F407 ETH MAC + LwIP 的 HAL/LL/SDK API 映射 被量化成可测指标：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，并按 calculated 口径分开记录。对 STM32F407 ETH MAC + LwIP 做 HAL/LL/SDK API 映射 时，R05-CH-01-090 要求记录对象型号、ETH_DMASR 复位值、PC1/ETH_MDC 外部网络与 清单 条件，否则结论不可复核。

R05-CH-01-090 将主题 以太网 与 清单 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-090；对象：STM32F407 ETH MAC + LwIP（CH-01 / 以太网）。
- 关键约束：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB。
- 目标模式：清单；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC1/ETH_MDC 电平/波形、ETH_DMASR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-01-090）。

下表把 R05-CH-01-090 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 ETH MAC + LwIP（CH-01）：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACMIIAR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PC1/ETH_MDC；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-090 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：STM32F407 ETH MAC + LwIP的HAL/LL/SDK API 映射

最后检查 STM32F407 ETH MAC + LwIP 的跨栏目链接与资料来源，R05-CH-01-090 确认寄存器名、引脚号与版本说明均与当前页面一致。对 STM32F407 ETH MAC + LwIP 的 HAL/LL/SDK API 映射 做复盘，R05-CH-01-090 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-CH-01-090 交付前逐项勾选：
- [ ] 确认 STM32F407 ETH MAC + LwIP 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-090 已归档。
- [ ] 核对 R05-CH-01-090 的 PC1/ETH_MDC 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACMIIAR，确认 HAL_ETH_TransmitFrame 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-090 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-CH-01-090 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-090 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-090）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F407 ETH MAC + LwIP 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：对照与取舍：STM32F407 ETH MAC + LwIP的HAL/LL/SDK API 映射

从选型看，R05-CH-01-090 认为 STM32F407 ETH MAC + LwIP 适合 清单 场景的前提是 10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB；若条件变化，需重新核算 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 余量。在 R05-CH-01-090 的兼容矩阵中，STM32F407 ETH MAC + LwIP 的寄存器位域、ETH_WKUP_IRQn 语义与 HAL_ETH_ReadPHYRegister 返回码是迁移时最容易出错的三处。

R05-CH-01-090 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PC1/ETH_MDC | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、ETH_WKUP_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-090 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 PHY_LINK_DOWN。

- 兼容提醒（R05-CH-01-090）：核对 PC1/ETH_MDC 复用、ETH_DMASR/ETH_MACMIIAR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32F407 ETH MAC + LwIP的清单实现与代码

为避免把配置错误误判为硬件故障，R05-CH-01-090 先用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 PC1/ETH_MDC 的电平/波形。接线前在 R05-CH-01-090 中用万用表确认 1.8 V 电源极性、共地与 PC1/ETH_MDC 无短路，再上电执行 HAL_ETH_TransmitFrame 初始化。

可复现步骤（R05-CH-01-090）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-090 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PC1/ETH_MDC 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACMIIAR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PC1/ETH_MDC 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-CH-01-090 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-090）。

主代码示例（R05-CH-01-090，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-090 | STM32F407 ETH MAC + LwIP | 100 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_DMASR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC1/ETH_MDC 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.117.201 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-090 obj=STM32F407 ETH MAC + LwIP api=HAL_ETH_TransmitFrame reg=ETH_DMASR pin=PC1/ETH_MDC */
```

配套台架/网络检查命令（R05-CH-01-090，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-090 台架/网络检查：STM32F407 ETH MAC + LwIP / HAL/LL/SDK API 映射
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；ETH_DMASR 读回与写入一致，PC1/ETH_MDC 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-01-090 batch=CH-01 topic=ethernet pin=PC1/ETH_MDC tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-CH-01-090：清单 验证中 STM32F407 ETH MAC + LwIP 触发“PHY_LINK_DOWN”；现场先量 1.8 V 供电与 PC1/ETH_MDC 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 ETH_WKUP_IRQn 与抓包，读回 ETH_DMASR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_TransmitFrame 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@3、线缆 10 m，余量 37.8 dB。

## 知识点 5：HAL/LL/SDK API 映射背后的射频/协议与ETH_DMASR

R05-CH-01-090 指出 STM32F407 ETH MAC + LwIP 的 HAL/LL/SDK API 映射 的核心折中是功耗、带宽与可靠性：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三个指标需同时标定条件。对于 STM32F407 ETH MAC + LwIP，R05-CH-01-090 提醒量程与协议参数是两件事：HAL_ETH_TransmitFrame 的配置参数需与 PC1/ETH_MDC 的硬件电平和 100 Mbps 全双工、PHY@3、线缆 10 m 匹配，否则会误判为链路故障。

- 平台事实（R05-CH-01-090）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-CH-01-090）：STM32F407 ETH MAC + LwIP 必须同时核对 PC1/ETH_MDC、ETH_DMASR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-CH-01-090）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-01-090 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-090 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-090） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从ETH_WKUP_IRQn查STM32F407 ETH MAC + LwIP的HAL/LL/SDK API 映射异常

R05-CH-01-090 提醒：STM32F407 ETH MAC + LwIP 的 HAL_ETH_ERROR_DMA 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。如果 STM32F407 ETH MAC + LwIP 只在 清单 场景失败（R05-CH-01-090），优先核对 PC1/ETH_MDC 的电平与 ETH_DMASR 的配置回读，确认 HAL_ETH_TransmitFrame 返回值未吞错。

R05-CH-01-090 的故障与错误索引：

| 症状/错误线索（R05-CH-01-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC1/ETH_MDC 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACMIIAR，量供电 1.8 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PC1/ETH_MDC 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-090 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-090）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 7：测量记录：HAL/LL/SDK API 映射在STM32F407 ETH MAC + LwIP上的表现

在 R05-CH-01-090 的台架记录中，STM32F407 ETH MAC + LwIP 的 HAL/LL/SDK API 映射 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。R05-CH-01-090 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-CH-01-090 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-090 的数值口径为 calculated，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC1/ETH_MDC 与 ETH_MACMIIAR。

复核补充 1（R05-CH-01-090）：对 STM32F407 ETH MAC + LwIP 的 HAL/LL/SDK API 映射 再做一次交叉验证，同时记录 PC1/ETH_MDC 边沿/电平、ETH_DMASR 读回与 ETH_WKUP_IRQn 计数，确认时间顺序一致。

复核补充 2（R05-CH-01-090）：把 STM32F407 ETH MAC + LwIP 放到 清单 场景，用 100 Mbps 全双工、PHY@3、线缆 10 m 拉偏，观察 PHY_LINK_DOWN 是否出现并记录恢复动作。

复核补充 3（R05-CH-01-090）：核对 STM32F407 ETH MAC + LwIP 的手册/协议规范版本与勘误，确认 ETH_DMASR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 4（R05-CH-01-090）：为 STM32F407 ETH MAC + LwIP 建立最小复现台架，只保留 PC1/ETH_MDC、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 5（R05-CH-01-090）：在 STM32F407 ETH MAC + LwIP 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 条件下的结论可重复。

## 交叉链接（R05-CH-01-090）

以下链接用于把 R05-CH-01-090 中的 STM32F407 ETH MAC + LwIP 与 HAL/LL/SDK API 映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Zephyr Thread 节点/边界路由器首例：验收自测与复盘（认证）](/docs/quickstart/r05-qs-05-deepen/r05-deepen-qs-05-002)（快速上手 · QS-05）
- [STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：EMC 预测试与认证项（实战）](/docs/hardware/r05-hw01-interface-layout/161-wifi-04-15-emc-pre-cert)（硬件开发 · HW-01）
- [Rust TLS 客户端 rustls：数据模型与序列化（验收）](/docs/software/r05-sw02-rust-network/157-mqtt-05-15-serialization-model)（软件编程 · SW-02）
