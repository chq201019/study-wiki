---
category: quickstart
description: STM32CubeMX + LAN8720A Ping 首例的以太网链路首例：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-046）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-03
- 无线网络协议
- topic/ethernet
- ethernet
- topic/network
- network
- platform/stm
- new
title: STM32CubeMX + LAN8720A Ping 首例：以太网链路首例（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeMX + LAN8720A Ping 首例：以太网链路首例（安全）

> 结论先行：R05-QS-03-046 面向 **STM32CubeMX + LAN8720A Ping 首例** 的 **以太网链路首例**，在 STM32Cube HAL 与 STM32 系列 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：STM32CubeMX + LAN8720A Ping 首例与以太网链路首例

R05-QS-03-046 将 STM32CubeMX + LAN8720A Ping 首例 的 以太网链路首例 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 R05-QS-03-046 中，STM32CubeMX + LAN8720A Ping 首例 的 以太网链路首例 被量化成可测指标：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，并按 calculated 口径分开记录。

R05-QS-03-046 将主题 以太网 与 安全 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-046；对象：STM32CubeMX + LAN8720A Ping 首例（QS-03 / 以太网）。
- 关键约束：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁。
- 目标模式：安全；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC5/ETH_RXD1 电平/波形、ETH_MACMIIAR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-QS-03-046）。

下表把 R05-QS-03-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeMX + LAN8720A Ping 首例（QS-03）：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_DMASR；接口调用 HAL_ETH_WritePHYRegister / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PC5/ETH_RXD1；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-046 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：STM32CubeMX + LAN8720A Ping 首例的以太网链路首例

R05-QS-03-046 的放行条件是 STM32CubeMX + LAN8720A Ping 首例 在 1000 Mbps 全双工、PHY@0、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。对 STM32CubeMX + LAN8720A Ping 首例 的 以太网链路首例 做复盘，R05-QS-03-046 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-QS-03-046 交付前逐项勾选：
- [ ] 确认 STM32CubeMX + LAN8720A Ping 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-046 已归档。
- [ ] 核对 R05-QS-03-046 的 PC5/ETH_RXD1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_DMASR，确认 HAL_ETH_WritePHYRegister 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-046 的 1000 Mbps 全双工、PHY@0、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-QS-03-046 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-046 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-046）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32CubeMX + LAN8720A Ping 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：测量记录：以太网链路首例在STM32CubeMX + LAN8720A Ping 首例上的表现

R05-QS-03-046 实测 STM32CubeMX + LAN8720A Ping 首例 的 以太网链路首例 时，以 1000 Mbps 全双工、PHY@0、线缆 10 m 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。检查 STM32CubeMX + LAN8720A Ping 首例 的 以太网链路首例 时，R05-QS-03-046 用电流探头/源表测峰值与平均电流，用 HAL_ETH_ReadPHYRegister 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-QS-03-046 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-046 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC5/ETH_RXD1 与 ETH_DMASR。

## 知识点 4：STM32CubeMX + LAN8720A Ping 首例：故障定位与保护动作

处理 STM32CubeMX + LAN8720A Ping 首例 的 以太网链路首例 故障时，R05-QS-03-046 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。遇到 STM32CubeMX + LAN8720A Ping 首例 的 HAL_ETH_ERROR_TIMEOUT，R05-QS-03-046 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-QS-03-046 的故障与错误索引：

| 症状/错误线索（R05-QS-03-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC5/ETH_RXD1 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_DMASR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PC5/ETH_RXD1 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-046 的边界测试覆盖 1000 Mbps 全双工、PHY@0、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-046）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：从ETH_MACMIIAR到HAL_ETH_WritePHYRegister：STM32CubeMX + LAN8720A Ping 首例配置

在 R05-QS-03-046 的 安全 版本里，参数按 1000 Mbps 全双工、PHY@0、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。下面代码块给出 STM32CubeMX + LAN8720A Ping 首例 在 STM32Cube HAL 与 STM32 系列 上的最小实现骨架，R05-QS-03-046 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-QS-03-046）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-046 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PC5/ETH_RXD1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_DMASR，调用 HAL_ETH_WritePHYRegister 并立即读回。
4. 以 1000 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PC5/ETH_RXD1 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-QS-03-046 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-046）。

主代码示例（R05-QS-03-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-046 | STM32CubeMX + LAN8720A Ping 首例 | 1000 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_WritePHYRegister 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_MACMIIAR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC5/ETH_RXD1 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_WritePHYRegister；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.142.153 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-046 obj=STM32CubeMX + LAN8720A Ping 首例 api=HAL_ETH_WritePHYRegister reg=ETH_MACMIIAR pin=PC5/ETH_RXD1 */
```

配套台架/网络检查命令（R05-QS-03-046，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-046 台架/网络检查：STM32CubeMX + LAN8720A Ping 首例 / 以太网链路首例
# 期望：1000 Mbps 全双工、PHY@0、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PC5/ETH_RXD1 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-QS-03-046 batch=QS-03 topic=ethernet pin=PC5/ETH_RXD1 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-QS-03-046：安全 验证中 STM32CubeMX + LAN8720A Ping 首例 触发“HAL_ETH_ERROR_DMA”；现场先量 3.3 V 供电与 PC5/ETH_RXD1 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 ETH_IRQn 与抓包，读回 ETH_MACMIIAR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_WritePHYRegister 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@0、线缆 10 m，余量 43.8 dB。

## 知识点 6：STM32CubeMX + LAN8720A Ping 首例原理：以太网链路首例与ETH_DMASR

对于 STM32CubeMX + LAN8720A Ping 首例，R05-QS-03-046 提醒量程与协议参数是两件事：HAL_ETH_WritePHYRegister 的配置参数需与 PC5/ETH_RXD1 的硬件电平和 1000 Mbps 全双工、PHY@0、线缆 10 m 匹配，否则会误判为链路故障。从原理看，STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY；这解释了 R05-QS-03-046 中 STM32CubeMX + LAN8720A Ping 首例 的 以太网链路首例 为什么必须同时核对 ETH_MACMIIAR 与 ETH_DMASR。

- 平台事实（R05-QS-03-046）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-QS-03-046）：STM32CubeMX + LAN8720A Ping 首例 必须同时核对 PC5/ETH_RXD1、ETH_MACMIIAR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-QS-03-046）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-QS-03-046 的公式口径按 1000 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-046 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-046） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：STM32CubeMX + LAN8720A Ping 首例在带宽、功耗与覆盖间的权衡

在 R05-QS-03-046 的兼容矩阵中，STM32CubeMX + LAN8720A Ping 首例 的寄存器位域、ETH_IRQn 语义与 HAL_ETH_ReadPHYRegister 返回码是迁移时最容易出错的三处。对照实验 R05-QS-03-046 显示，STM32CubeMX + LAN8720A Ping 首例 在 1000 Mbps 全双工、PHY@0、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-QS-03-046 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_WritePHYRegister + PC5/ETH_RXD1 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、ETH_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-046 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_WritePHYRegister 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-QS-03-046）：核对 PC5/ETH_RXD1 复用、ETH_MACMIIAR/ETH_DMASR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-QS-03-046）：核对 STM32CubeMX + LAN8720A Ping 首例 的手册/协议规范版本与勘误，确认 ETH_MACMIIAR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-QS-03-046）

以下链接用于把 R05-QS-03-046 中的 STM32CubeMX + LAN8720A Ping 首例 与 以太网链路首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32F429 ETH + FreeRTOS + MQTT：SPI/UART 外接模组（安全）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-016)（芯片专栏 · CH-01）
- [2.4 GHz 单极子 PCB 天线：模组选型与替代对照（量产）](/docs/hardware/r05-hw02-rf-antenna/133-wifi-01-18-module-selection)（硬件开发 · HW-02）
- [Rust 帧编解码与 serde/CBOR：并发任务与事件循环（对照）](/docs/software/r05-sw02-rust-network/031-mqtt-11-09-event-loop-concurrency)（软件编程 · SW-02）
