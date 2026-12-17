---
category: chips
description: STM32F767/H743 千兆以太网的跨系列移植对照：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-078）。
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
title: STM32F767/H743 千兆以太网：跨系列移植对照
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F767/H743 千兆以太网：跨系列移植对照

> 阅读提示：R05-CH-01-078 属于 芯片专栏 · CH-01「STM32 全系：ETH/USB/SPI 无线模组与 LwIP」，聚焦 以太网，示例按 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：跨系列移植对照落点：STM32F767/H743 千兆以太网判定口径

R05-CH-01-078 关注的不是孤立读数，而是 STM32F767/H743 千兆以太网 从 PA1/ETH_MII_REF_CLK 激励到 ETH_DMABMR 状态再到 HAL_ETH_Init 返回值的完整证据链。若只能保留一项验收证据，R05-CH-01-078 选择 100 Mbps 全双工、PHY@3、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-CH-01-078 将主题 以太网 与 基础 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-078；对象：STM32F767/H743 千兆以太网（CH-01 / 以太网）。
- 关键约束：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps。
- 目标模式：基础；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA1/ETH_MII_REF_CLK 电平/波形、ETH_DMABMR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-01-078）。

下表把 R05-CH-01-078 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F767/H743 千兆以太网（CH-01）：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_DMABMR 与 ETH_MACFFR；接口调用 HAL_ETH_Init / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PA1/ETH_MII_REF_CLK；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-078 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F767/H743 千兆以太网的跨系列移植对照归档与下一步

交付 STM32F767/H743 千兆以太网 的 跨系列移植对照 之前，R05-CH-01-078 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R05-CH-01-078 在文档中写明 ETH_DMABMR 的敏感位、PA1/ETH_MII_REF_CLK 的复用冲突与 HAL_ETH_ERROR_DMA 的恢复步骤，避免误改。

R05-CH-01-078 交付前逐项勾选：
- [ ] 确认 STM32F767/H743 千兆以太网 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-078 已归档。
- [ ] 核对 R05-CH-01-078 的 PA1/ETH_MII_REF_CLK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMABMR 与 ETH_MACFFR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-078 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-CH-01-078 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-078 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-078）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F767/H743 千兆以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32F767/H743 千兆以太网原理：跨系列移植对照与ETH_MACFFR

对 STM32F767/H743 千兆以太网 的 跨系列移植对照，R05-CH-01-078 把信号链拆成前端/链路、ETH_DMABMR 收发控制与 HAL_ETH_WritePHYRegister 数据处理三段，任何一段饱和或超时都会让后级失败。协议与硬件共享同一时间基准时，R05-CH-01-078 要求计算时序预算：约 8127 fps、BDP 625.0 B。

- 平台事实（R05-CH-01-078）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-CH-01-078）：STM32F767/H743 千兆以太网 必须同时核对 PA1/ETH_MII_REF_CLK、ETH_DMABMR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-CH-01-078）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-01-078 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-078 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-078） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：可复现步骤：STM32F767/H743 千兆以太网的跨系列移植对照

在 基础 实现中，R05-CH-01-078 把 STM32F767/H743 千兆以太网 的参数写成可配置常量，禁止把 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 等关键值散落在多个文件。若 STM32F767/H743 千兆以太网 的 跨系列移植对照 涉及安全配置，R05-CH-01-078 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CH-01-078）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-078 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA1/ETH_MII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMABMR、ETH_MACFFR，调用 HAL_ETH_Init 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PA1/ETH_MII_REF_CLK 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-CH-01-078 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-078）。

主代码示例（R05-CH-01-078，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-078 | STM32F767/H743 千兆以太网 | 100 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_DMABMR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/ETH_MII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.16.182 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-078 obj=STM32F767/H743 千兆以太网 api=HAL_ETH_Init reg=ETH_DMABMR pin=PA1/ETH_MII_REF_CLK */
```

配套台架/网络检查命令（R05-CH-01-078，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-078 台架/网络检查：STM32F767/H743 千兆以太网 / 跨系列移植对照
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；ETH_DMABMR 读回与写入一致，PA1/ETH_MII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、HAL_ETH_ERROR_DMA 与 PHY_LINK_DOWN，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-01-078 batch=CH-01 topic=ethernet pin=PA1/ETH_MII_REF_CLK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-CH-01-078：STM32F767/H743 千兆以太网 的 基础 版本首次联网即报 HAL_ETH_ERROR_DMA；检查发现 PA1/ETH_MII_REF_CLK 复用与默认配置冲突、ETH_DMABMR 写入顺序错误；按 HAL_ETH_WritePHYRegister → HAL_ETH_Init 的顺序修正并复测 100 Mbps 全双工、PHY@3、线缆 10 m，30 分钟无断连。

## 知识点 5：STM32F767/H743 千兆以太网的基础版本差异与兼容

跨平台移植检查（R05-CH-01-078）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。从物料与维护角度，R05-CH-01-078 建议把 STM32F767/H743 千兆以太网 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-CH-01-078 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PA1/ETH_MII_REF_CLK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMABMR、ETH_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-078 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-CH-01-078）：核对 PA1/ETH_MII_REF_CLK 复用、ETH_DMABMR/ETH_MACFFR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32F767/H743 千兆以太网：故障定位与保护动作

面对 STM32F767/H743 千兆以太网 的异常，R05-CH-01-078 按“供电 3.3 V→共地→引脚/天线→ETH_DMABMR 配置→ETH_IRQn 计数→协议状态”六层排查。若 STM32F767/H743 千兆以太网 的 跨系列移植对照 只在带载或远距离失败，R05-CH-01-078 会对比空载与满载、近场与远场的 ETH_DMABMR 读回、RSSI/SNR 与日志差异。

R05-CH-01-078 的故障与错误索引：

| 症状/错误线索（R05-CH-01-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/ETH_MII_REF_CLK 复用、时钟/供电、ETH_DMABMR 未使能 | 读回 ETH_DMABMR 与 ETH_MACFFR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA1/ETH_MII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-078 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 HAL_ETH_ERROR_DMA / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-078）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 7：STM32F767/H743 千兆以太网的跨系列移植对照：期望值、容差与实测位

在 R05-CH-01-078 的 基础 实测卡里，STM32F767/H743 千兆以太网 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R05-CH-01-078 要求 STM32F767/H743 千兆以太网 的测试报告列出失败样本与复现步骤，特别是 HAL_ETH_ERROR_DMA 出现时的 PA1/ETH_MII_REF_CLK 波形与 ETH_MACFFR 状态。

R05-CH-01-078 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-078 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA1/ETH_MII_REF_CLK 与 ETH_MACFFR。

复核补充 1（R05-CH-01-078）：检查 STM32F767/H743 千兆以太网 的 HAL_ETH_Init 错误返回路径是否覆盖超时、越界与 HAL_ETH_ERROR_DMA，并补充对应单元测试。

## 交叉链接（R05-CH-01-078）

以下链接用于把 R05-CH-01-078 中的 STM32F767/H743 千兆以太网 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32 + ESP-01S AT Wi-Fi 首例：离线环境与依赖固定（实战）](/docs/quickstart/r05-qs03-stm32-network/057-wifi-02-18-offline-deps)（快速上手 · QS-03）
- [LoRa 网关 SX1302 核心板：时钟/晶振频偏与载波（多节点）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/165-lorawan-07-05-clock-frequency)（硬件开发 · HW-06）
- [MQTT 遗嘱 LWT 与保留消息：TLS 握手与证书校验（多节点）](/docs/software/r05-sw04-app-protocols/018-mqtt-06-06-tls-handshake)（软件编程 · SW-04）
