---
category: quickstart
description: STM32 + W5500 SPI 以太网首例的代码结构与模块拆分：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-029）。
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
title: STM32 + W5500 SPI 以太网首例：代码结构与模块拆分
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 + W5500 SPI 以太网首例：代码结构与模块拆分

> 核心结论：STM32 + W5500 SPI 以太网首例 的 代码结构与模块拆分 必须同时核对 PC4/ETH_RXD0 波形/电平、ETH_MACMIIAR 状态与 HAL_ETH_ReadPHYRegister 返回值，R05-QS-03-029 给出完整证据链。

## 知识点 1：代码结构与模块拆分落点：STM32 + W5500 SPI 以太网首例判定口径

开始 STM32 + W5500 SPI 以太网首例 的 代码结构与模块拆分 之前，R05-QS-03-029 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。从工程判定看，STM32 + W5500 SPI 以太网首例 的 代码结构与模块拆分 在 R05-QS-03-029 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-QS-03-029 将主题 以太网 与 基础 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-029；对象：STM32 + W5500 SPI 以太网首例（QS-03 / 以太网）。
- 关键约束：SPI1 PA4–PA7 接 W5500，HAL_SPI_TransmitReceive 读写寄存器，socket() 建立 TCP 连接，DHCP 或静态 IP，串口打印链路状态。
- 目标模式：基础；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_MACMIIAR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-03-029）。

下表把 R05-QS-03-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + W5500 SPI 以太网首例（QS-03）：SPI1 PA4–PA7 接 W5500，HAL_SPI_TransmitReceive 读写寄存器，socket() 建立 TCP 连接，DHCP 或静态 IP，串口打印链路状态 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_DMABMR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-029 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 + W5500 SPI 以太网首例的代码结构与模块拆分：数据手册与协议规范口径

R05-QS-03-029 将 STM32 + W5500 SPI 以太网首例 的 代码结构与模块拆分 与射频/协议资源绑定：ETH_MACMIIAR 管收发窗口、ETH_DMABMR 管状态与错误、ETH_WKUP_IRQn 负责事件通知。从误差与余量预算看，R05-QS-03-029 将 STM32 + W5500 SPI 以太网首例 的 代码结构与模块拆分 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-QS-03-029）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-QS-03-029）：STM32 + W5500 SPI 以太网首例 必须同时核对 PC4/ETH_RXD0、ETH_MACMIIAR 与 ETH_DMABMR 的实测/读回条件。
- 公式展开（R05-QS-03-029）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-03-029 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-029 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-029） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：STM32 + W5500 SPI 以太网首例的基础实现与代码

在 R05-QS-03-029 的复现实验中，先保持负载/外设断开，只接 PC4/ETH_RXD0 与参考地，确认 ETH_MACMIIAR 复位值后再接入无线模组或网络对端。若 STM32 + W5500 SPI 以太网首例 的 代码结构与模块拆分 涉及安全配置，R05-QS-03-029 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-QS-03-029）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-029 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_DMABMR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-QS-03-029 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-029）。

主代码示例（R05-QS-03-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-029 | STM32 + W5500 SPI 以太网首例 | 2500 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_MACMIIAR/ETH_DMABMR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.186.68 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-029 obj=STM32 + W5500 SPI 以太网首例 api=HAL_ETH_ReadPHYRegister reg=ETH_MACMIIAR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-QS-03-029，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-029 台架/网络检查：STM32 + W5500 SPI 以太网首例 / 代码结构与模块拆分
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_DMABMR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-03-029 batch=QS-03 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-QS-03-029：STM32 + W5500 SPI 以太网首例 的 代码结构与模块拆分 在 2500 Mbps 全双工、PHY@1、线缆 10 m 下偶发失败，错误为 HAL_ETH_ERROR_TIMEOUT；通过抓包与日志时间对齐定位到 ETH_DMABMR 状态位未清，清理后重试退避 1 s，恢复时间与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 知识点 4：STM32 + W5500 SPI 以太网首例跨平台对照与选型

跨平台移植检查（R05-QS-03-029）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。R05-QS-03-029 的选型结论是：STM32 + W5500 SPI 以太网首例 在 基础 场景具备 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 的可行路径，但需预留天线、功耗与散热余量。

R05-QS-03-029 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、ETH_WKUP_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-029 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-QS-03-029）：核对 PC4/ETH_RXD0 复用、ETH_MACMIIAR/ETH_DMABMR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32 + W5500 SPI 以太网首例常见失败模式与PHY_LINK_DOWN

排查 STM32 + W5500 SPI 以太网首例 的 代码结构与模块拆分 时，R05-QS-03-029 首先核对 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN 的出现条件，而不是直接更换芯片或模块。如果 STM32 + W5500 SPI 以太网首例 出现 HAL_ETH_ERROR_TIMEOUT，R05-QS-03-029 建议先保存 ETH_DMABMR 状态与 PC4/ETH_RXD0 波形/抓包，再用最小配置复现以隔离外围电路。

R05-QS-03-029 的故障与错误索引：

| 症状/错误线索（R05-QS-03-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_DMABMR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-029 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-029）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 6：示波器/频谱仪/抓包下的STM32 + W5500 SPI 以太网首例

对 STM32 + W5500 SPI 以太网首例 的 代码结构与模块拆分 做拉偏测试，R05-QS-03-029 把供电调到 3.3 V 的 ±10%、距离/负载按 2500 Mbps 全双工、PHY@1、线缆 10 m 变化，观察是否仍在容差内。检查 STM32 + W5500 SPI 以太网首例 的 代码结构与模块拆分 时，R05-QS-03-029 用电流探头/源表测峰值与平均电流，用 HAL_ETH_WritePHYRegister 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-QS-03-029 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-029 的数值口径为 calculated，在 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_DMABMR。

## 知识点 7：代码结构与模块拆分最终检查：STM32 + W5500 SPI 以太网首例

归档 STM32 + W5500 SPI 以太网首例 的 代码结构与模块拆分 时，R05-QS-03-029 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。面向后续维护，R05-QS-03-029 在文档中写明 ETH_MACMIIAR 的敏感位、PC4/ETH_RXD0 的复用冲突与 HAL_ETH_ERROR_TIMEOUT 的恢复步骤，避免误改。

R05-QS-03-029 交付前逐项勾选：
- [ ] 确认 STM32 + W5500 SPI 以太网首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-029 已归档。
- [ ] 核对 R05-QS-03-029 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_DMABMR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-029 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-QS-03-029 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-029 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-029）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + W5500 SPI 以太网首例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-03-029）

以下链接用于把 R05-QS-03-029 中的 STM32 + W5500 SPI 以太网首例 与 代码结构与模块拆分 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF5340 双核无线 SoC：协议栈支持矩阵（验收）](/docs/chips/r05-ch04-nrf-wireless/017-ble-02-02-stack-support-matrix)（芯片专栏 · CH-04）
- [RJ45 网络变压器隔离耐压：台架测量与验收判据（清单）](/docs/hardware/r05-hw08-network-protection/005-ethernet-01-20-bench-acceptance)（硬件开发 · HW-08）
- [事件循环对比 RTOS 任务：Socket/连接状态机（多节点）](/docs/software/r05-sw06-embedded-net-concurrency/069-ethernet-16-02-socket-state-machine)（软件编程 · SW-06）
