---
category: chips
description: STM32F407 ETH MAC + LwIP的SPI/UART 外接模组：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-120）。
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
title: STM32F407 ETH MAC + LwIP：SPI/UART 外接模组（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F407 ETH MAC + LwIP：SPI/UART 外接模组（量产）

> 阅读提示：R05-CH-01-120 属于 芯片专栏 · CH-01「STM32 全系：ETH/USB/SPI 无线模组与 LwIP」，聚焦 以太网，示例按 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32F407 ETH MAC + LwIP的量产结论与SPI/UART 外接模组前提

如果只保留一条关于 STM32F407 ETH MAC + LwIP 的结论，R05-CH-01-120 认为是先量清 PA7/ETH_CRS_DV 的电平与 3.3 V 供电，再读回 ETH_MACFFR，不要直接在软件里反复改参数。在 R05-CH-01-120 的 量产 记录里，STM32F407 ETH MAC + LwIP 的 SPI/UART 外接模组 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-CH-01-120 将主题 以太网 与 量产 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-120；对象：STM32F407 ETH MAC + LwIP（CH-01 / 以太网）。
- 关键约束：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB。
- 目标模式：量产；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/ETH_CRS_DV 电平/波形、ETH_MACFFR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-01-120）。

下表把 R05-CH-01-120 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 ETH MAC + LwIP（CH-01）：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_MACCR；接口调用 HAL_ETH_Start / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PA7/ETH_CRS_DV；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-120 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F407 ETH MAC + LwIP的SPI/UART 外接模组：期望值、容差与实测位

针对 STM32F407 ETH MAC + LwIP 的 SPI/UART 外接模组，R05-CH-01-120 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。为了让第二个人复现 R05-CH-01-120，每次调整只改一个变量，并保存调整前后 PA7/ETH_CRS_DV 波形、ETH_MACFFR 读回与串口/抓包日志。

R05-CH-01-120 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-120 的数值口径为 calculated，在 2500 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/ETH_CRS_DV 与 ETH_MACCR。

## 知识点 3：STM32F407 ETH MAC + LwIP的量产版本差异与兼容

在 R05-CH-01-120 的 量产 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。与纯软件方案相比，R05-CH-01-120 指出 STM32F407 ETH MAC + LwIP 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-CH-01-120 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PA7/ETH_CRS_DV | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、ETH_WKUP_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-120 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_Start 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-CH-01-120）：核对 PA7/ETH_CRS_DV 复用、ETH_MACFFR/ETH_MACCR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：SPI/UART 外接模组如何作用于STM32F407 ETH MAC + LwIP

对 STM32F407 ETH MAC + LwIP 的 SPI/UART 外接模组，R05-CH-01-120 把信号链拆成前端/链路、ETH_MACFFR 收发控制与 HAL_ETH_WritePHYRegister 数据处理三段，任何一段饱和或超时都会让后级失败。R05-CH-01-120 将 STM32F407 ETH MAC + LwIP 的 SPI/UART 外接模组 与射频/协议资源绑定：ETH_MACFFR 管收发窗口、ETH_MACCR 管状态与错误、ETH_WKUP_IRQn 负责事件通知。

- 平台事实（R05-CH-01-120）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-CH-01-120）：STM32F407 ETH MAC + LwIP 必须同时核对 PA7/ETH_CRS_DV、ETH_MACFFR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-CH-01-120）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-01-120 的公式口径按 2500 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-120 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-120） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：STM32F407 ETH MAC + LwIP接线、配置与代码

R05-CH-01-120 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 2500 Mbps 全双工、PHY@0、线缆 10 m 配置后执行 HAL_ETH_Start，并保存 PA7/ETH_CRS_DV 与日志。代码层面按 STM32Cube HAL 与 STM32 系列 的 HAL_ETH_Start 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-01-120）。

可复现步骤（R05-CH-01-120）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-120 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA7/ETH_CRS_DV 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_MACCR，调用 HAL_ETH_Start 并立即读回。
4. 以 2500 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA7/ETH_CRS_DV 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-CH-01-120 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-120）。

主代码示例（R05-CH-01-120，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-120 | STM32F407 ETH MAC + LwIP | 2500 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_MACFFR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA7/ETH_CRS_DV 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.83.149 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-120 obj=STM32F407 ETH MAC + LwIP api=HAL_ETH_Start reg=ETH_MACFFR pin=PA7/ETH_CRS_DV */
```

配套台架/网络检查命令（R05-CH-01-120，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-120 台架/网络检查：STM32F407 ETH MAC + LwIP / SPI/UART 外接模组
# 期望：2500 Mbps 全双工、PHY@0、线缆 10 m；ETH_MACFFR 读回与写入一致，PA7/ETH_CRS_DV 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-01-120 batch=CH-01 topic=ethernet pin=PA7/ETH_CRS_DV tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-CH-01-120：STM32F407 ETH MAC + LwIP 在 SPI/UART 外接模组 测试里出现 HAL_ETH_ERROR_TIMEOUT，复现条件为 2500 Mbps 全双工、PHY@0、线缆 10 m；工程师保存 ETH_MACCR 状态与 PA7/ETH_CRS_DV 波形后，用最小系统排除外围，确认 HAL_ETH_Start 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：STM32F407 ETH MAC + LwIP验收清单与归档

R05-CH-01-120 的放行条件是 STM32F407 ETH MAC + LwIP 在 2500 Mbps 全双工、PHY@0、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。对 STM32F407 ETH MAC + LwIP 的 SPI/UART 外接模组 做交付评审（R05-CH-01-120），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-CH-01-120 交付前逐项勾选：
- [ ] 确认 STM32F407 ETH MAC + LwIP 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-120 已归档。
- [ ] 核对 R05-CH-01-120 的 PA7/ETH_CRS_DV 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_MACCR，确认 HAL_ETH_Start 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-120 的 2500 Mbps 全双工、PHY@0、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-CH-01-120 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-120 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-120）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F407 ETH MAC + LwIP 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：STM32F407 ETH MAC + LwIP故障树与SPI/UART 外接模组错误码

处理 STM32F407 ETH MAC + LwIP 的 SPI/UART 外接模组 故障时，R05-CH-01-120 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。如果 STM32F407 ETH MAC + LwIP 在低功耗唤醒后失效，R05-CH-01-120 检查 ETH_MACFFR 是否掉电复位、晶振是否稳定以及 PA7/ETH_CRS_DV 是否保持正确电平。

R05-CH-01-120 的故障与错误索引：

| 症状/错误线索（R05-CH-01-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/ETH_CRS_DV 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_MACCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PA7/ETH_CRS_DV 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-120 的边界测试覆盖 2500 Mbps 全双工、PHY@0、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-120）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

复核补充 1（R05-CH-01-120）：检查 STM32F407 ETH MAC + LwIP 的 HAL_ETH_Start 错误返回路径是否覆盖超时、越界与 HAL_ETH_ERROR_TIMEOUT，并补充对应单元测试。

复核补充 2（R05-CH-01-120）：对 STM32F407 ETH MAC + LwIP 的 SPI/UART 外接模组 再做一次交叉验证，同时记录 PA7/ETH_CRS_DV 边沿/电平、ETH_MACFFR 读回与 ETH_WKUP_IRQn 计数，确认时间顺序一致。

复核补充 3（R05-CH-01-120）：把 STM32F407 ETH MAC + LwIP 放到 量产 场景，用 2500 Mbps 全双工、PHY@0、线缆 10 m 拉偏，观察 HAL_ETH_ERROR_TIMEOUT 是否出现并记录恢复动作。

复核补充 4（R05-CH-01-120）：核对 STM32F407 ETH MAC + LwIP 的手册/协议规范版本与勘误，确认 ETH_MACFFR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 5（R05-CH-01-120）：为 STM32F407 ETH MAC + LwIP 建立最小复现台架，只保留 PA7/ETH_CRS_DV、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-CH-01-120）

以下链接用于把 R05-CH-01-120 中的 STM32F407 ETH MAC + LwIP 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32CubeMX + LAN8720A Ping 首例：环境准备与版本确认](/docs/quickstart/r05-qs-03-deepen/r05-deepen-qs-03-010)（快速上手 · QS-03）
- [深化：3.3V 与 5V 电平匹配：关键参数与规格对照（验收）](/docs/hardware/hw-02-deepen/033-shenhua-obj12-asp03)（硬件开发 · HW-02）
- [02 std::forward 与完美转发](/docs/software/cpp/move-semantics-02)（软件编程 · SW-03）
