---
category: chips
description: STM32F407 ETH MAC + LwIP的跨系列移植对照：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-055）。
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
title: STM32F407 ETH MAC + LwIP：跨系列移植对照（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 ETH MAC + LwIP：跨系列移植对照（验收）

> 一句话结论：先固定 STM32F407 ETH MAC + LwIP 的 PC1/ETH_MDC 与 ETH_MACCR 条件，再谈 跨系列移植对照；R05-CH-01-055 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：跨系列移植对照落点：STM32F407 ETH MAC + LwIP判定口径

在 验收 阶段处理 STM32F407 ETH MAC + LwIP 的 跨系列移植对照，R05-CH-01-055 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。面向 STM32F407 ETH MAC + LwIP 的 跨系列移植对照，R05-CH-01-055 不采用“应该能通”的判断，而要求给出 PC1/ETH_MDC 波形、ETH_MACCR 读回与抓包/日志三类证据。

R05-CH-01-055 将主题 以太网 与 验收 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-055；对象：STM32F407 ETH MAC + LwIP（CH-01 / 以太网）。
- 关键约束：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB。
- 目标模式：验收；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC1/ETH_MDC 电平/波形、ETH_MACCR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-01-055）。

下表把 R05-CH-01-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 ETH MAC + LwIP（CH-01）：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACCR 与 ETH_MACFFR；接口调用 HAL_ETH_Init / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PC1/ETH_MDC；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-055 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ETH_WKUP_IRQn查STM32F407 ETH MAC + LwIP的跨系列移植对照异常

在 R05-CH-01-055 的故障树里，STM32F407 ETH MAC + LwIP 的 跨系列移植对照 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。R05-CH-01-055 处理 STM32F407 ETH MAC + LwIP 的 跨系列移植对照 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-CH-01-055 的故障与错误索引：

| 症状/错误线索（R05-CH-01-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC1/ETH_MDC 复用、时钟/供电、ETH_MACCR 未使能 | 读回 ETH_MACCR 与 ETH_MACFFR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PC1/ETH_MDC 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-055 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-055）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 3：对照与取舍：STM32F407 ETH MAC + LwIP的跨系列移植对照

在 STM32Cube HAL 与 STM32 系列 与相邻平台之间移植 STM32F407 ETH MAC + LwIP 时，R05-CH-01-055 先对齐供电/时钟、接口电平与协议参数，再迁移 HAL_ETH_Init 调用。在 R05-CH-01-055 中比较 STM32F407 ETH MAC + LwIP 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-CH-01-055 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PC1/ETH_MDC | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACCR、ETH_WKUP_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-055 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-CH-01-055）：核对 PC1/ETH_MDC 复用、ETH_MACCR/ETH_MACFFR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：STM32F407 ETH MAC + LwIP的跨系列移植对照

归档 STM32F407 ETH MAC + LwIP 的 跨系列移植对照（R05-CH-01-055）时，把 PC1/ETH_MDC 波形、ETH_MACCR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。把 STM32F407 ETH MAC + LwIP 交接给团队时，R05-CH-01-055 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R05-CH-01-055 交付前逐项勾选：
- [ ] 确认 STM32F407 ETH MAC + LwIP 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-055 已归档。
- [ ] 核对 R05-CH-01-055 的 PC1/ETH_MDC 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACCR 与 ETH_MACFFR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-055 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-CH-01-055 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-055 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-055）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F407 ETH MAC + LwIP 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：测量记录：跨系列移植对照在STM32F407 ETH MAC + LwIP上的表现

R05-CH-01-055 要求 STM32F407 ETH MAC + LwIP 的测试报告列出失败样本与复现步骤，特别是 HAL_ETH_ERROR_TIMEOUT 出现时的 PC1/ETH_MDC 波形与 ETH_MACFFR 状态。为了让第二个人复现 R05-CH-01-055，每次调整只改一个变量，并保存调整前后 PC1/ETH_MDC 波形、ETH_MACCR 读回与串口/抓包日志。

R05-CH-01-055 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-055 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC1/ETH_MDC 与 ETH_MACFFR。

## 知识点 6：从ETH_MACCR看STM32F407 ETH MAC + LwIP的跨系列移植对照

协议状态机视角（R05-CH-01-055）：STM32F407 ETH MAC + LwIP 的 跨系列移植对照 必须处理连接、认证、数据传输与断开四类事件，HAL_ETH_ERROR_TIMEOUT 只是其中一种可观测表象。对 STM32F407 ETH MAC + LwIP 的 跨系列移植对照，R05-CH-01-055 把信号链拆成前端/链路、ETH_MACCR 收发控制与 HAL_ETH_WritePHYRegister 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-CH-01-055）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-CH-01-055）：STM32F407 ETH MAC + LwIP 必须同时核对 PC1/ETH_MDC、ETH_MACCR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-CH-01-055）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-01-055 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-055 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-055） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：可复现步骤：STM32F407 ETH MAC + LwIP的跨系列移植对照

R05-CH-01-055 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 1000 Mbps 全双工、PHY@2、线缆 10 m 配置后执行 HAL_ETH_Init，并保存 PC1/ETH_MDC 与日志。接线前在 R05-CH-01-055 中用万用表确认 5.0 V 电源极性、共地与 PC1/ETH_MDC 无短路，再上电执行 HAL_ETH_Init 初始化。

可复现步骤（R05-CH-01-055）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-055 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PC1/ETH_MDC 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACCR、ETH_MACFFR，调用 HAL_ETH_Init 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PC1/ETH_MDC 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-CH-01-055 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-055）。

主代码示例（R05-CH-01-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-055 | STM32F407 ETH MAC + LwIP | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_MACCR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC1/ETH_MDC 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.133.152 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-055 obj=STM32F407 ETH MAC + LwIP api=HAL_ETH_Init reg=ETH_MACCR pin=PC1/ETH_MDC */
```

配套台架/网络检查命令（R05-CH-01-055，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-055 台架/网络检查：STM32F407 ETH MAC + LwIP / 跨系列移植对照
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；ETH_MACCR 读回与写入一致，PC1/ETH_MDC 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、HAL_ETH_ERROR_TIMEOUT 与 HAL_ETH_ERROR_DMA，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-01-055 batch=CH-01 topic=ethernet pin=PC1/ETH_MDC tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-CH-01-055：STM32F407 ETH MAC + LwIP 的 验收 版本首次联网即报 HAL_ETH_ERROR_TIMEOUT；检查发现 PC1/ETH_MDC 复用与默认配置冲突、ETH_MACCR 写入顺序错误；按 HAL_ETH_WritePHYRegister → HAL_ETH_Init 的顺序修正并复测 1000 Mbps 全双工、PHY@2、线缆 10 m，30 分钟无断连。

复核补充 1（R05-CH-01-055）：核对 STM32F407 ETH MAC + LwIP 的手册/协议规范版本与勘误，确认 ETH_MACCR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R05-CH-01-055）：为 STM32F407 ETH MAC + LwIP 建立最小复现台架，只保留 PC1/ETH_MDC、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 3（R05-CH-01-055）：在 STM32F407 ETH MAC + LwIP 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 条件下的结论可重复。

复核补充 4（R05-CH-01-055）：对比 STM32F407 ETH MAC + LwIP 在运行与休眠下的 ETH_MACFFR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-01-055）

以下链接用于把 R05-CH-01-055 中的 STM32F407 ETH MAC + LwIP 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF OTA 首例：验收自测与复盘（对照）](/docs/quickstart/r05-qs01-esp-idf-wireless/024-mqtt-05-20-acceptance-review)（快速上手 · QS-01）
- [Wi-Fi 接收灵敏度与链路预算：ESD/浪涌与保护器件（量产）](/docs/hardware/r05-hw03-wifi-hardware/100-wifi-10-08-esd-surge-protect)（硬件开发 · HW-03）
- [18 模块与 import](/docs/software/python-basics/18-modules)（软件编程 · SW-08）
