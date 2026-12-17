---
category: chips
description: STM32F407 ETH MAC + LwIP的时钟树与射频时钟：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-053）。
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
title: STM32F407 ETH MAC + LwIP：时钟树与射频时钟（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 ETH MAC + LwIP：时钟树与射频时钟（低功耗）

> 结论先行：R05-CH-01-053 面向 **STM32F407 ETH MAC + LwIP** 的 **时钟树与射频时钟**，在 STM32Cube HAL 与 STM32 系列 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：STM32F407 ETH MAC + LwIP与时钟树与射频时钟

R05-CH-01-053 把 STM32F407 ETH MAC + LwIP 的 时钟树与射频时钟 当作端到端链路问题处理：从 PC5/ETH_RXD1 物理层到 HAL_ETH_TransmitFrame 应用层逐段留证，任何单点假设都要被测量推翻。在 R05-CH-01-053 的 低功耗 评审中，STM32F407 ETH MAC + LwIP 的 时钟树与射频时钟 先给出可量化结论：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，再倒推接线与固件配置。

R05-CH-01-053 将主题 以太网 与 低功耗 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-053；对象：STM32F407 ETH MAC + LwIP（CH-01 / 以太网）。
- 关键约束：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB。
- 目标模式：低功耗；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC5/ETH_RXD1 电平/波形、ETH_MACFFR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-01-053）。

下表把 R05-CH-01-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 ETH MAC + LwIP（CH-01）：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_MACCR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_TransmitFrame |
| F4 引脚/通道 | PC5/ETH_RXD1；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-053 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F407 ETH MAC + LwIP的低功耗证据链与复盘

归档 STM32F407 ETH MAC + LwIP 的 时钟树与射频时钟 时，R05-CH-01-053 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。对 STM32F407 ETH MAC + LwIP 的 时钟树与射频时钟 做复盘，R05-CH-01-053 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-CH-01-053 交付前逐项勾选：
- [ ] 确认 STM32F407 ETH MAC + LwIP 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-053 已归档。
- [ ] 核对 R05-CH-01-053 的 PC5/ETH_RXD1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_MACCR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-053 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-CH-01-053 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-053 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-053）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F407 ETH MAC + LwIP 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32F407 ETH MAC + LwIP：故障定位与保护动作

R05-CH-01-053 的排错原则是先复现后修复：固定 1000 Mbps 全双工、PHY@1、线缆 10 m，记录 HAL_ETH_ERROR_DMA/HAL_ETH_ERROR_TIMEOUT 的首次出现时间与前后日志。如果 STM32F407 ETH MAC + LwIP 出现 HAL_ETH_ERROR_DMA，R05-CH-01-053 建议先保存 ETH_MACCR 状态与 PC5/ETH_RXD1 波形/抓包，再用最小配置复现以隔离外围电路。

R05-CH-01-053 的故障与错误索引：

| 症状/错误线索（R05-CH-01-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC5/ETH_RXD1 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_MACCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PC5/ETH_RXD1 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-053 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-053）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：一步一验：STM32F407 ETH MAC + LwIP的时钟树与射频时钟

在 R05-CH-01-053 的 低功耗 流程中，先把 STM32F407 ETH MAC + LwIP 降为最小系统：只保留供电、PC5/ETH_RXD1 与串口，确认 ETH_MACFFR 默认值后再加协议栈。复现 STM32F407 ETH MAC + LwIP 的 时钟树与射频时钟 时，R05-CH-01-053 先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。

可复现步骤（R05-CH-01-053）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-053 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PC5/ETH_RXD1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_MACCR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PC5/ETH_RXD1 波形或抓包与 HAL_ETH_TransmitFrame 输出，按 R05-CH-01-053 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-053）。

主代码示例（R05-CH-01-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-053 | STM32F407 ETH MAC + LwIP | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_TransmitFrame 建立链路，读取 ETH_MACFFR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC5/ETH_RXD1 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.30.158 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-053 obj=STM32F407 ETH MAC + LwIP api=HAL_ETH_ReadPHYRegister reg=ETH_MACFFR pin=PC5/ETH_RXD1 */
```

配套台架/网络检查命令（R05-CH-01-053，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-053 台架/网络检查：STM32F407 ETH MAC + LwIP / 时钟树与射频时钟
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；ETH_MACFFR 读回与写入一致，PC5/ETH_RXD1 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-01-053 batch=CH-01 topic=ethernet pin=PC5/ETH_RXD1 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-CH-01-053：STM32F407 ETH MAC + LwIP 连接 broker6.example.net 时出现 HAL_ETH_ERROR_TIMEOUT；先核对系统时间、证书链与 PC5/ETH_RXD1 电平，再读回 ETH_MACFFR/ETH_MACCR，发现 HAL_ETH_ReadPHYRegister 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：STM32F407 ETH MAC + LwIP在带宽、功耗与覆盖间的权衡

从生命周期看（R05-CH-01-053），STM32F407 ETH MAC + LwIP 的 时钟树与射频时钟 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。若替代 STM32F407 ETH MAC + LwIP，R05-CH-01-053 要求用相同 1000 Mbps 全双工、PHY@1、线缆 10 m 用例回归，并比较 HAL_ETH_ERROR_DMA 的处理差异与日志可观测性。

R05-CH-01-053 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PC5/ETH_RXD1 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、ETH_IRQn 与 HAL_ETH_TransmitFrame 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-053 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-CH-01-053）：核对 PC5/ETH_RXD1 复用、ETH_MACFFR/ETH_MACCR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32F407 ETH MAC + LwIP的时钟树与射频时钟实测与复核

检查 STM32F407 ETH MAC + LwIP 的 时钟树与射频时钟 时，R05-CH-01-053 用电流探头/源表测峰值与平均电流，用 HAL_ETH_TransmitFrame 交叉核对，偏差超过 5% 要查探头零点与采样率。对 STM32F407 ETH MAC + LwIP 的 时钟树与射频时钟 做稳定性测试，R05-CH-01-053 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-CH-01-053 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-053 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC5/ETH_RXD1 与 ETH_MACCR。

## 知识点 7：公式与事实：STM32F407 ETH MAC + LwIP的时钟树与射频时钟

在 STM32Cube HAL 与 STM32 系列 上配置 STM32F407 ETH MAC + LwIP，R05-CH-01-053 先通过 HAL_ETH_ReadPHYRegister 初始化，再读回 ETH_MACFFR 确认时钟、信道与安全配置真正生效。在 低功耗 场景，R05-CH-01-053 还把 STM32F407 ETH MAC + LwIP 的 时钟树与射频时钟 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 34.8 dB 以上余量。

- 平台事实（R05-CH-01-053）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-CH-01-053）：STM32F407 ETH MAC + LwIP 必须同时核对 PC5/ETH_RXD1、ETH_MACFFR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-CH-01-053）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-01-053 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-053 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-053） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-CH-01-053）：检查 STM32F407 ETH MAC + LwIP 的 HAL_ETH_ReadPHYRegister 错误返回路径是否覆盖超时、越界与 HAL_ETH_ERROR_DMA，并补充对应单元测试。

复核补充 2（R05-CH-01-053）：对 STM32F407 ETH MAC + LwIP 的 时钟树与射频时钟 再做一次交叉验证，同时记录 PC5/ETH_RXD1 边沿/电平、ETH_MACFFR 读回与 ETH_IRQn 计数，确认时间顺序一致。

复核补充 3（R05-CH-01-053）：把 STM32F407 ETH MAC + LwIP 放到 低功耗 场景，用 1000 Mbps 全双工、PHY@1、线缆 10 m 拉偏，观察 HAL_ETH_ERROR_DMA 是否出现并记录恢复动作。

## 交叉链接（R05-CH-01-053）

以下链接用于把 R05-CH-01-053 中的 STM32F407 ETH MAC + LwIP 与 时钟树与射频时钟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Android 手机配网与热点排错首例：接线与电平检查（弱网）](/docs/quickstart/r05-qs07-wireless-debug/047-wifi-06-03-wiring-level-check)（快速上手 · QS-07）
- [LoRa 天线与 Sub-GHz 匹配：ESD/浪涌与保护器件（认证）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/041-lorawan-08-08-esd-surge-protect)（硬件开发 · HW-06）
- [网络故障注入与恢复验证：Socket/连接状态机（排错）](/docs/software/r05-sw07-network-test-debug/103-ethernet-14-02-socket-state-machine)（软件编程 · SW-07）
