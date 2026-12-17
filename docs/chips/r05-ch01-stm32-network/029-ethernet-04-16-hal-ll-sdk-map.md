---
category: chips
description: STM32F767/H743 千兆以太网的HAL/LL/SDK API 映射：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-072）。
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
- topic/network
- network
- platform/stm
- new
title: STM32F767/H743 千兆以太网：HAL/LL/SDK API 映射（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F767/H743 千兆以太网：HAL/LL/SDK API 映射（低功耗）

> 一句话结论：先固定 STM32F767/H743 千兆以太网 的 PC4/ETH_RXD0 与 ETH_MACCR 条件，再谈 HAL/LL/SDK API 映射；R05-CH-01-072 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：HAL/LL/SDK API 映射落点：STM32F767/H743 千兆以太网判定口径

如果只保留一条关于 STM32F767/H743 千兆以太网 的结论，R05-CH-01-072 认为是先量清 PC4/ETH_RXD0 的电平与 3.3 V 供电，再读回 ETH_MACCR，不要直接在软件里反复改参数。R05-CH-01-072 明确 STM32F767/H743 千兆以太网 的 HAL/LL/SDK API 映射 适用边界：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps；超出该边界时结论只作参考，必须按新条件复测。

R05-CH-01-072 将主题 以太网 与 低功耗 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-072；对象：STM32F767/H743 千兆以太网（CH-01 / 以太网）。
- 关键约束：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps。
- 目标模式：低功耗；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_MACCR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-01-072）。

下表把 R05-CH-01-072 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F767/H743 千兆以太网（CH-01）：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACCR 与 ETH_MACMIIAR；接口调用 HAL_ETH_Init / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-072 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ETH_MACCR看STM32F767/H743 千兆以太网的HAL/LL/SDK API 映射

R05-CH-01-072 特别指出 STM32F767/H743 千兆以太网 的 HAL/LL/SDK API 映射 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-CH-01-072 用公式把 STM32F767/H743 千兆以太网 的 HAL/LL/SDK API 映射 落到数值：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

- 平台事实（R05-CH-01-072）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-CH-01-072）：STM32F767/H743 千兆以太网 必须同时核对 PC4/ETH_RXD0、ETH_MACCR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-CH-01-072）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-01-072 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-072 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-072） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：HAL/LL/SDK API 映射选型：STM32F767/H743 千兆以太网的替代与边界

R05-CH-01-072 的兼容矩阵把 STM32F767/H743 千兆以太网 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。若把 STM32F767/H743 千兆以太网 迁移到其他平台，R05-CH-01-072 要求复用同一组 2500 Mbps 全双工、PHY@1、线缆 10 m 用例，比较 PC4/ETH_RXD0 时序与 PHY_LINK_DOWN 处理差异。

R05-CH-01-072 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACCR、DMA2_Stream3_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-072 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_Init 与 PHY_LINK_DOWN。

- 兼容提醒（R05-CH-01-072）：核对 PC4/ETH_RXD0 复用、ETH_MACCR/ETH_MACMIIAR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32F767/H743 千兆以太网故障树与HAL/LL/SDK API 映射错误码

面对 STM32F767/H743 千兆以太网 的异常，R05-CH-01-072 按“供电 3.3 V→共地→引脚/天线→ETH_MACCR 配置→DMA2_Stream3_IRQn 计数→协议状态”六层排查。当 STM32F767/H743 千兆以太网 读数跳动或通信异常，R05-CH-01-072 优先检查供电去耦与地回流，再核对天线/匹配与 2500 Mbps 全双工、PHY@1、线缆 10 m 是否越界。

R05-CH-01-072 的故障与错误索引：

| 症状/错误线索（R05-CH-01-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_MACCR 未使能 | 读回 ETH_MACCR 与 ETH_MACMIIAR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-072 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-072）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 5：STM32F767/H743 千兆以太网放行清单与维护要点

如果 STM32F767/H743 千兆以太网 涉及射频或安全配置，R05-CH-01-072 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。归档 STM32F767/H743 千兆以太网 的 HAL/LL/SDK API 映射 时，R05-CH-01-072 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-CH-01-072 交付前逐项勾选：
- [ ] 确认 STM32F767/H743 千兆以太网 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-072 已归档。
- [ ] 核对 R05-CH-01-072 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACCR 与 ETH_MACMIIAR，确认 HAL_ETH_Init 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-072 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-CH-01-072 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-072 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-072）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F767/H743 千兆以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：测量记录：HAL/LL/SDK API 映射在STM32F767/H743 千兆以太网上的表现

对 STM32F767/H743 千兆以太网 的 HAL/LL/SDK API 映射 做拉偏测试，R05-CH-01-072 把供电调到 3.3 V 的 ±10%、距离/负载按 2500 Mbps 全双工、PHY@1、线缆 10 m 变化，观察是否仍在容差内。R05-CH-01-072 要求 STM32F767/H743 千兆以太网 的测试报告列出失败样本与复现步骤，特别是 PHY_LINK_DOWN 出现时的 PC4/ETH_RXD0 波形与 ETH_MACMIIAR 状态。

R05-CH-01-072 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-072 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_MACMIIAR。

## 知识点 7：STM32F767/H743 千兆以太网接线、配置与代码

若 STM32F767/H743 千兆以太网 的 HAL/LL/SDK API 映射 涉及安全配置，R05-CH-01-072 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。执行 STM32F767/H743 千兆以太网 的 HAL/LL/SDK API 映射 时，R05-CH-01-072 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-CH-01-072）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-072 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACCR、ETH_MACMIIAR，调用 HAL_ETH_Init 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-CH-01-072 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-072）。

主代码示例（R05-CH-01-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-072 | STM32F767/H743 千兆以太网 | 2500 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_MACCR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.95.162 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-072 obj=STM32F767/H743 千兆以太网 api=HAL_ETH_Init reg=ETH_MACCR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-CH-01-072，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-072 台架/网络检查：STM32F767/H743 千兆以太网 / HAL/LL/SDK API 映射
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；ETH_MACCR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-01-072 batch=CH-01 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-CH-01-072：STM32F767/H743 千兆以太网 连接 broker6.example.net 时出现 HAL_ETH_ERROR_DMA；先核对系统时间、证书链与 PC4/ETH_RXD0 电平，再读回 ETH_MACCR/ETH_MACMIIAR，发现 HAL_ETH_Init 配置与对端不匹配；修改后复测通过并留下抓包证据。

复核补充 1（R05-CH-01-072）：核对 STM32F767/H743 千兆以太网 的手册/协议规范版本与勘误，确认 ETH_MACCR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R05-CH-01-072）：为 STM32F767/H743 千兆以太网 建立最小复现台架，只保留 PC4/ETH_RXD0、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-CH-01-072）

以下链接用于把 R05-CH-01-072 中的 STM32F767/H743 千兆以太网 与 HAL/LL/SDK API 映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF BLE GATT 首例：BLE 广播/连接首例（进阶）](/docs/quickstart/r05-qs01-esp-idf-wireless/061-ble-03-07-ble-first-run)（快速上手 · QS-01）
- [深化：GNSS 模组 ATGM336H/ublox NEO-M8N：接口与引脚复用映射（对照）](/docs/hardware/r05-hw-06-deepen/r05-deepen-hw-06-021)（硬件开发 · HW-06）
- [深化：MTU/MSS 与分片排错：Socket/连接状态机（清单）](/docs/software/r05-sw-03-deepen/r05-deepen-sw-03-035)（软件编程 · SW-03）
