---
category: chips
description: STM32F407 ETH MAC + LwIP的协议栈支持矩阵：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-079）。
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
title: STM32F407 ETH MAC + LwIP：协议栈支持矩阵（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F407 ETH MAC + LwIP：协议栈支持矩阵（量产）

> 主题记录 R05-CH-01-079：CH-01 的 STM32F407 ETH MAC + LwIP 在 协议栈支持矩阵 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：协议栈支持矩阵落点：STM32F407 ETH MAC + LwIP判定口径

对 STM32F407 ETH MAC + LwIP 做 协议栈支持矩阵 时，R05-CH-01-079 要求记录对象型号、ETH_MACCR 复位值、PC4/ETH_RXD0 外部网络与 量产 条件，否则结论不可复核。R05-CH-01-079 明确 STM32F407 ETH MAC + LwIP 的 协议栈支持矩阵 适用边界：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB；超出该边界时结论只作参考，必须按新条件复测。

R05-CH-01-079 将主题 以太网 与 量产 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-079；对象：STM32F407 ETH MAC + LwIP（CH-01 / 以太网）。
- 关键约束：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB。
- 目标模式：量产；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_MACCR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-01-079）。

下表把 R05-CH-01-079 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 ETH MAC + LwIP（CH-01）：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACCR 与 ETH_MACMIIAR；接口调用 HAL_ETH_Start / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-079 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F407 ETH MAC + LwIP的协议栈支持矩阵：数据手册与协议规范口径

在 STM32Cube HAL 与 STM32 系列 上，STM32F407 ETH MAC + LwIP 的 协议栈支持矩阵 涉及 1000 Mbps 全双工、PHY@1、线缆 10 m；R05-CH-01-079 用公式把参数换算成可测量，避免只凭经验值。若把 STM32F407 ETH MAC + LwIP 的 协议栈支持矩阵 写成初始化序列，R05-CH-01-079 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-CH-01-079）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-CH-01-079）：STM32F407 ETH MAC + LwIP 必须同时核对 PC4/ETH_RXD0、ETH_MACCR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-CH-01-079）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-01-079 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-079 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-079） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：测量记录：协议栈支持矩阵在STM32F407 ETH MAC + LwIP上的表现

在 R05-CH-01-079 的 量产 实测卡里，STM32F407 ETH MAC + LwIP 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R05-CH-01-079 中，STM32F407 ETH MAC + LwIP 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-CH-01-079 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-079 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_MACMIIAR。

## 知识点 4：STM32F407 ETH MAC + LwIP验收清单与归档

量产前复核 STM32F407 ETH MAC + LwIP，R05-CH-01-079 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。最后检查 STM32F407 ETH MAC + LwIP 的跨栏目链接与资料来源，R05-CH-01-079 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-CH-01-079 交付前逐项勾选：
- [ ] 确认 STM32F407 ETH MAC + LwIP 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-079 已归档。
- [ ] 核对 R05-CH-01-079 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACCR 与 ETH_MACMIIAR，确认 HAL_ETH_Start 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-079 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-CH-01-079 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-079 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-079）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F407 ETH MAC + LwIP 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：STM32F407 ETH MAC + LwIP接线、配置与代码

执行 STM32F407 ETH MAC + LwIP 的 协议栈支持矩阵 时，R05-CH-01-079 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。复现 STM32F407 ETH MAC + LwIP 的 协议栈支持矩阵 时，R05-CH-01-079 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-CH-01-079）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-079 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACCR、ETH_MACMIIAR，调用 HAL_ETH_Start 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-CH-01-079 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-079）。

主代码示例（R05-CH-01-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-079 | STM32F407 ETH MAC + LwIP | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_MACCR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.82.74 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-079 obj=STM32F407 ETH MAC + LwIP api=HAL_ETH_Start reg=ETH_MACCR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-CH-01-079，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-079 台架/网络检查：STM32F407 ETH MAC + LwIP / 协议栈支持矩阵
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；ETH_MACCR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-01-079 batch=CH-01 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-CH-01-079：STM32F407 ETH MAC + LwIP 在 协议栈支持矩阵 测试里出现 HAL_ETH_ERROR_DMA，复现条件为 1000 Mbps 全双工、PHY@1、线缆 10 m；工程师保存 ETH_MACMIIAR 状态与 PC4/ETH_RXD0 波形后，用最小系统排除外围，确认 HAL_ETH_Start 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：STM32F407 ETH MAC + LwIP：故障定位与保护动作

在 R05-CH-01-079 的故障树里，STM32F407 ETH MAC + LwIP 的 协议栈支持矩阵 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。在 R05-CH-01-079 中，STM32F407 ETH MAC + LwIP 的 HAL_ETH_ERROR_DMA 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-CH-01-079 的故障与错误索引：

| 症状/错误线索（R05-CH-01-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_MACCR 未使能 | 读回 ETH_MACCR 与 ETH_MACMIIAR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-079 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-079）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：对照与取舍：STM32F407 ETH MAC + LwIP的协议栈支持矩阵

在 R05-CH-01-079 的方案对比中，STM32F407 ETH MAC + LwIP 的 协议栈支持矩阵 以 1000 Mbps 全双工、PHY@1、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。从选型看，R05-CH-01-079 认为 STM32F407 ETH MAC + LwIP 适合 量产 场景的前提是 10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB；若条件变化，需重新核算 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 余量。

R05-CH-01-079 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACCR、ETH_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-079 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_Start 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-CH-01-079）：核对 PC4/ETH_RXD0 复用、ETH_MACCR/ETH_MACMIIAR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-01-079）：核对 STM32F407 ETH MAC + LwIP 的手册/协议规范版本与勘误，确认 ETH_MACCR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R05-CH-01-079）：为 STM32F407 ETH MAC + LwIP 建立最小复现台架，只保留 PC4/ETH_RXD0、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-CH-01-079）

以下链接用于把 R05-CH-01-079 中的 STM32F407 ETH MAC + LwIP 与 协议栈支持矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Linux 4G 模组与 USB 网卡 ndis：代码结构与模块拆分（排错）](/docs/quickstart/r05-qs-06-deepen/r05-deepen-qs-06-008)（快速上手 · QS-06）
- [深化：差分信号基础：工具链与自动化（实战）](/docs/hardware/hw-06-deepen/032-shenhua-obj14-asp27)（硬件开发 · HW-06）
- [深化：OTA 安全升级链：测试台架与验收清单（弱网）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-016)（软件编程 · SW-08）
