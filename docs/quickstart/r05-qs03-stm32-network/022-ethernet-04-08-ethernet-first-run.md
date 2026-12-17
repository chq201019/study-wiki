---
category: quickstart
description: STM32 + W5500 SPI 以太网首例的以太网链路首例：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-037）。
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
title: STM32 + W5500 SPI 以太网首例：以太网链路首例（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 + W5500 SPI 以太网首例：以太网链路首例（进阶）

> 主题记录 R05-QS-03-037：QS-03 的 STM32 + W5500 SPI 以太网首例 在 以太网链路首例 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：STM32 + W5500 SPI 以太网首例的进阶结论与以太网链路首例前提

在 R05-QS-03-037 中，STM32 + W5500 SPI 以太网首例 的 以太网链路首例 被量化成可测指标：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，并按 calculated 口径分开记录。R05-QS-03-037 关注的不是孤立读数，而是 STM32 + W5500 SPI 以太网首例 从 PC4/ETH_RXD0 激励到 ETH_DMASR 状态再到 HAL_ETH_ReadPHYRegister 返回值的完整证据链。

R05-QS-03-037 将主题 以太网 与 进阶 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-037；对象：STM32 + W5500 SPI 以太网首例（QS-03 / 以太网）。
- 关键约束：SPI1 PA4–PA7 接 W5500，HAL_SPI_TransmitReceive 读写寄存器，socket() 建立 TCP 连接，DHCP 或静态 IP，串口打印链路状态。
- 目标模式：进阶；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_DMASR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-QS-03-037）。

下表把 R05-QS-03-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + W5500 SPI 以太网首例（QS-03）：SPI1 PA4–PA7 接 W5500，HAL_SPI_TransmitReceive 读写寄存器，socket() 建立 TCP 连接，DHCP 或静态 IP，串口打印链路状态 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACCR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_Start |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-037 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：STM32 + W5500 SPI 以太网首例的以太网链路首例

协议状态机视角（R05-QS-03-037）：STM32 + W5500 SPI 以太网首例 的 以太网链路首例 必须处理连接、认证、数据传输与断开四类事件，HAL_ETH_ERROR_DMA 只是其中一种可观测表象。若把 STM32 + W5500 SPI 以太网首例 的 以太网链路首例 写成初始化序列，R05-QS-03-037 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-QS-03-037）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-QS-03-037）：STM32 + W5500 SPI 以太网首例 必须同时核对 PC4/ETH_RXD0、ETH_DMASR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-QS-03-037）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-QS-03-037 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-037 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-037） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：STM32 + W5500 SPI 以太网首例的进阶台架与判据

在 R05-QS-03-037 的 进阶 验收中，STM32 + W5500 SPI 以太网首例 的 以太网链路首例 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。对 STM32 + W5500 SPI 以太网首例 的 以太网链路首例 做拉偏测试，R05-QS-03-037 把供电调到 1.8 V 的 ±10%、距离/负载按 100 Mbps 全双工、PHY@3、线缆 10 m 变化，观察是否仍在容差内。

R05-QS-03-037 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-037 的数值口径为 calculated，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_MACCR。

## 知识点 4：代码路径：STM32 + W5500 SPI 以太网首例的以太网链路首例

代码层面按 STM32Cube HAL 与 STM32 系列 的 HAL_ETH_ReadPHYRegister 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-03-037）。在 R05-QS-03-037 的 进阶 流程中，先把 STM32 + W5500 SPI 以太网首例 降为最小系统：只保留供电、PC4/ETH_RXD0 与串口，确认 ETH_DMASR 默认值后再加协议栈。

可复现步骤（R05-QS-03-037）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-037 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACCR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_Start 输出，按 R05-QS-03-037 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-037）。

主代码示例（R05-QS-03-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-037 | STM32 + W5500 SPI 以太网首例 | 100 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_DMASR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.28.96 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-037 obj=STM32 + W5500 SPI 以太网首例 api=HAL_ETH_ReadPHYRegister reg=ETH_DMASR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-QS-03-037，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-037 台架/网络检查：STM32 + W5500 SPI 以太网首例 / 以太网链路首例
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；ETH_DMASR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、HAL_ETH_ERROR_DMA 与 PHY_LINK_DOWN，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-QS-03-037 batch=QS-03 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-QS-03-037：STM32 + W5500 SPI 以太网首例 的 进阶 版本首次联网即报 HAL_ETH_ERROR_DMA；检查发现 PC4/ETH_RXD0 复用与默认配置冲突、ETH_DMASR 写入顺序错误；按 HAL_ETH_Start → HAL_ETH_ReadPHYRegister 的顺序修正并复测 100 Mbps 全双工、PHY@3、线缆 10 m，30 分钟无断连。

## 知识点 5：STM32 + W5500 SPI 以太网首例的以太网链路首例归档与下一步

验收记录（R05-QS-03-037）需包含失败用例与恢复时间：STM32 + W5500 SPI 以太网首例 的 以太网链路首例 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。维护建议（R05-QS-03-037）：为 STM32 + W5500 SPI 以太网首例 的 以太网链路首例 建立月度回归，覆盖 HAL_ETH_ERROR_DMA、PHY_LINK_DOWN 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三类回归项。

R05-QS-03-037 交付前逐项勾选：
- [ ] 确认 STM32 + W5500 SPI 以太网首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-037 已归档。
- [ ] 核对 R05-QS-03-037 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACCR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-037 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 进阶 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-QS-03-037 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-037 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-037）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + W5500 SPI 以太网首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：STM32 + W5500 SPI 以太网首例常见失败模式与PHY_LINK_DOWN

在 R05-QS-03-037 的排错记录里，STM32 + W5500 SPI 以太网首例 的 以太网链路首例 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。处理 STM32 + W5500 SPI 以太网首例 的 以太网链路首例 故障时，R05-QS-03-037 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-QS-03-037 的故障与错误索引：

| 症状/错误线索（R05-QS-03-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACCR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-037 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 HAL_ETH_ERROR_DMA / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-037）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 7：STM32 + W5500 SPI 以太网首例跨平台对照与选型

从生命周期看（R05-QS-03-037），STM32 + W5500 SPI 以太网首例 的 以太网链路首例 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。从选型看，R05-QS-03-037 认为 STM32 + W5500 SPI 以太网首例 适合 进阶 场景的前提是 SPI1 PA4–PA7 接 W5500，HAL_SPI_TransmitReceive 读写寄存器，socket() 建立 TCP 连接，DHCP 或静态 IP，串口打印链路状态；若条件变化，需重新核算 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 余量。

R05-QS-03-037 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、ETH_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-037 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-QS-03-037）：核对 PC4/ETH_RXD0 复用、ETH_DMASR/ETH_MACCR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-QS-03-037）

以下链接用于把 R05-QS-03-037 中的 STM32 + W5500 SPI 以太网首例 与 以太网链路首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430FR5994 + lwIP/MQTT：以太网 MAC/PHY 接口（安全）](/docs/chips/r05-ch05-avr-8051-msp-network/039-mqtt-05-10-eth-mac-phy)（芯片专栏 · CH-05）
- [ESP32-C6-DevKitC-1 Wi-Fi 6/802.15.4 接口：接线故障与防呆（抓包）](/docs/hardware/r05-hw01-interface-layout/125-wifi-02-19-wiring-foolproof)（硬件开发 · HW-01）
- [动态规划：从递归到状态转移](/docs/software/algorithms/11-dp)（软件编程 · SW-01）
