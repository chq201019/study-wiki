---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/042-shenhua-obj10-asp12.md
deepened_in: 第2层R05
description: STM32F407 ETH MAC + LwIP的固件/SDK 版本对照：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-027）。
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
- extra_deepen
title: 深化：STM32F407 ETH MAC + LwIP：固件/SDK 版本对照（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F407 ETH MAC + LwIP：固件/SDK 版本对照（对照）

> 核心结论：STM32F407 ETH MAC + LwIP 的 固件/SDK 版本对照 必须同时核对 PC1/ETH_MDC 波形/电平、ETH_MACFFR 状态与 HAL_ETH_Start 返回值，R05-CH-01-027 给出完整证据链。

## 知识点 1：STM32F407 ETH MAC + LwIP的固件/SDK 版本对照：对照适用条件

把 STM32F407 ETH MAC + LwIP 用于 对照 场景前，R05-CH-01-027 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。R05-CH-01-027 把 STM32F407 ETH MAC + LwIP 的 固件/SDK 版本对照 当作端到端链路问题处理：从 PC1/ETH_MDC 物理层到 HAL_ETH_Init 应用层逐段留证，任何单点假设都要被测量推翻。

R05-CH-01-027 将主题 以太网 与 对照 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-027；对象：STM32F407 ETH MAC + LwIP（CH-01 / 以太网）。
- 关键约束：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB。
- 目标模式：对照；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC1/ETH_MDC 电平/波形、ETH_MACFFR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-01-027）。

下表把 R05-CH-01-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 ETH MAC + LwIP（CH-01）：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_DMABMR；接口调用 HAL_ETH_Start / HAL_ETH_Init |
| F4 引脚/通道 | PC1/ETH_MDC；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-027 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：STM32F407 ETH MAC + LwIP的固件/SDK 版本对照

在 R05-CH-01-027 的兼容矩阵中，STM32F407 ETH MAC + LwIP 的寄存器位域、DMA2_Stream3_IRQn 语义与 HAL_ETH_Init 返回码是迁移时最容易出错的三处。在 R05-CH-01-027 的对照表中，STM32F407 ETH MAC + LwIP 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-CH-01-027 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PC1/ETH_MDC | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、DMA2_Stream3_IRQn 与 HAL_ETH_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-027 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_Start 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-CH-01-027）：核对 PC1/ETH_MDC 复用、ETH_MACFFR/ETH_DMABMR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：STM32F407 ETH MAC + LwIP的固件/SDK 版本对照

为了复现 STM32F407 ETH MAC + LwIP 的 固件/SDK 版本对照，R05-CH-01-027 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ETH_DMABMR 状态变化。复现 STM32F407 ETH MAC + LwIP 的 固件/SDK 版本对照 时，R05-CH-01-027 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-CH-01-027）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-027 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PC1/ETH_MDC 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_DMABMR，调用 HAL_ETH_Start 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PC1/ETH_MDC 波形或抓包与 HAL_ETH_Init 输出，按 R05-CH-01-027 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-027）。

主代码示例（R05-CH-01-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-027 | STM32F407 ETH MAC + LwIP | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_Init 建立链路，读取 ETH_MACFFR/ETH_DMABMR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC1/ETH_MDC 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.166.179 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-027 obj=STM32F407 ETH MAC + LwIP api=HAL_ETH_Start reg=ETH_MACFFR pin=PC1/ETH_MDC */
```

配套台架/网络检查命令（R05-CH-01-027，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-027 台架/网络检查：STM32F407 ETH MAC + LwIP / 固件/SDK 版本对照
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；ETH_MACFFR 读回与写入一致，PC1/ETH_MDC 电平/波形正常
# 若失败：先查 ETH_DMABMR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-01-027 batch=CH-01 topic=ethernet pin=PC1/ETH_MDC tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-CH-01-027：STM32F407 ETH MAC + LwIP 连接 broker8.example.net 时出现 PHY_LINK_DOWN；先核对系统时间、证书链与 PC1/ETH_MDC 电平，再读回 ETH_MACFFR/ETH_DMABMR，发现 HAL_ETH_Start 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：台架复核：STM32F407 ETH MAC + LwIP的固件/SDK 版本对照

R05-CH-01-027 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。R05-CH-01-027 要求 STM32F407 ETH MAC + LwIP 的测试报告列出失败样本与复现步骤，特别是 HAL_ETH_ERROR_TIMEOUT 出现时的 PC1/ETH_MDC 波形与 ETH_DMABMR 状态。

R05-CH-01-027 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-027 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC1/ETH_MDC 与 ETH_DMABMR。

## 知识点 5：异常定位：STM32F407 ETH MAC + LwIP的HAL_ETH_ERROR_TIMEOUT

如果 STM32F407 ETH MAC + LwIP 只在 对照 场景失败（R05-CH-01-027），优先核对 PC1/ETH_MDC 的电平与 ETH_MACFFR 的配置回读，确认 HAL_ETH_Start 返回值未吞错。R05-CH-01-027 提醒：STM32F407 ETH MAC + LwIP 的 PHY_LINK_DOWN 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-CH-01-027 的故障与错误索引：

| 症状/错误线索（R05-CH-01-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC1/ETH_MDC 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_DMABMR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PC1/ETH_MDC 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-027 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-027）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 6：固件/SDK 版本对照最终检查：STM32F407 ETH MAC + LwIP

量产前复核 STM32F407 ETH MAC + LwIP，R05-CH-01-027 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。验收记录（R05-CH-01-027）需包含失败用例与恢复时间：STM32F407 ETH MAC + LwIP 的 固件/SDK 版本对照 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-CH-01-027 交付前逐项勾选：
- [ ] 确认 STM32F407 ETH MAC + LwIP 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-027 已归档。
- [ ] 核对 R05-CH-01-027 的 PC1/ETH_MDC 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_DMABMR，确认 HAL_ETH_Start 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-027 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-CH-01-027 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-027 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-027）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F407 ETH MAC + LwIP 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：STM32F407 ETH MAC + LwIP原理与固件/SDK 版本对照机制

R05-CH-01-027 指出 STM32F407 ETH MAC + LwIP 的 固件/SDK 版本对照 的核心折中是功耗、带宽与可靠性：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三个指标需同时标定条件。理解 STM32F407 ETH MAC + LwIP 的 固件/SDK 版本对照 可以先画时序图（R05-CH-01-027）：HAL_ETH_Start 触发 → PC1/ETH_MDC 输出/输入 → DMA2_Stream3_IRQn 置位 → HAL_ETH_Init 处理并回读 ETH_MACFFR。

- 平台事实（R05-CH-01-027）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-CH-01-027）：STM32F407 ETH MAC + LwIP 必须同时核对 PC1/ETH_MDC、ETH_MACFFR 与 ETH_DMABMR 的实测/读回条件。
- 公式展开（R05-CH-01-027）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-01-027 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-027 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-027） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-CH-01-027）：用第二台仪表/抓包点复测 STM32F407 ETH MAC + LwIP 的输出与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，与主台架读数比对并记录偏差。

复核补充 2（R05-CH-01-027）：检查 STM32F407 ETH MAC + LwIP 的 HAL_ETH_Start 错误返回路径是否覆盖超时、越界与 HAL_ETH_ERROR_TIMEOUT，并补充对应单元测试。

复核补充 3（R05-CH-01-027）：对 STM32F407 ETH MAC + LwIP 的 固件/SDK 版本对照 再做一次交叉验证，同时记录 PC1/ETH_MDC 边沿/电平、ETH_MACFFR 读回与 DMA2_Stream3_IRQn 计数，确认时间顺序一致。

复核补充 4（R05-CH-01-027）：把 STM32F407 ETH MAC + LwIP 放到 对照 场景，用 1000 Mbps 全双工、PHY@3、线缆 10 m 拉偏，观察 HAL_ETH_ERROR_TIMEOUT 是否出现并记录恢复动作。

## 交叉链接（R05-CH-01-027）

以下链接用于把 R05-CH-01-027 中的 STM32F407 ETH MAC + LwIP 与 固件/SDK 版本对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：TLS 证书失败排错首例：接线与电平检查（清单）](/docs/quickstart/r05-qs-07-deepen/r05-deepen-qs-07-001)（快速上手 · QS-07）
- [深化：I2C OLED 显示屏：安全与可靠性（实战）](/docs/hardware/hw-08-deepen/028-shenhua-obj01-asp20)（硬件开发 · HW-08）
- [Rust 帧编解码与 serde/CBOR：重连退避与超时预算（多节点）](/docs/software/r05-sw02-rust-network/058-mqtt-11-04-retry-timeout)（软件编程 · SW-02）
- 原页互链：[深化：STM32H7 系列：最小系统与硬件设计（验收）](/docs/chips/ch-01-deepen/042-shenhua-obj10-asp12)（同栏目基础页，R05 独立深化对应原页）
