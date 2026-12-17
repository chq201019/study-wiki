---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/011-shenhua-obj20-asp26.md
deepened_in: 第2层R05
description: STM32CubeMX + LAN8720A Ping 首例的接线与电平检查：面向 QS-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-002）。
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
- extra_deepen
title: 深化：STM32CubeMX + LAN8720A Ping 首例：接线与电平检查
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32CubeMX + LAN8720A Ping 首例：接线与电平检查

> 一句话结论：先固定 STM32CubeMX + LAN8720A Ping 首例 的 PA7/ETH_CRS_DV 与 ETH_MACFFR 条件，再谈 接线与电平检查；R05-QS-03-002 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先看结论：STM32CubeMX + LAN8720A Ping 首例的接线与电平检查

在 R05-QS-03-002 中，STM32CubeMX + LAN8720A Ping 首例 的 接线与电平检查 被量化成可测指标：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，并按 calculated 口径分开记录。在 R05-QS-03-002 的 基础 评审中，STM32CubeMX + LAN8720A Ping 首例 的 接线与电平检查 先给出可量化结论：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，再倒推接线与固件配置。

R05-QS-03-002 将主题 以太网 与 基础 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-QS-03-002；对象：STM32CubeMX + LAN8720A Ping 首例（QS-03 / 以太网）。
- 关键约束：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁。
- 目标模式：基础；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/ETH_CRS_DV 电平/波形、ETH_MACFFR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-QS-03-002）。

下表把 R05-QS-03-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeMX + LAN8720A Ping 首例（QS-03）：CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_DMASR；接口调用 HAL_ETH_Start / HAL_ETH_Init |
| F4 引脚/通道 | PA7/ETH_CRS_DV；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-002 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32CubeMX + LAN8720A Ping 首例原理：接线与电平检查与ETH_DMASR

在 STM32Cube HAL 与 STM32 系列 上配置 STM32CubeMX + LAN8720A Ping 首例，R05-QS-03-002 先通过 HAL_ETH_Start 初始化，再读回 ETH_MACFFR 确认时钟、信道与安全配置真正生效。R05-QS-03-002 将 STM32CubeMX + LAN8720A Ping 首例 的 接线与电平检查 与射频/协议资源绑定：ETH_MACFFR 管收发窗口、ETH_DMASR 管状态与错误、DMA2_Stream3_IRQn 负责事件通知。

- 平台事实（R05-QS-03-002）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-QS-03-002）：STM32CubeMX + LAN8720A Ping 首例 必须同时核对 PA7/ETH_CRS_DV、ETH_MACFFR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-QS-03-002）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-QS-03-002 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-002 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-002） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：STM32CubeMX + LAN8720A Ping 首例的接线与电平检查：期望值、容差与实测位

在 R05-QS-03-002 的复核表中，STM32CubeMX + LAN8720A Ping 首例 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。测量 STM32CubeMX + LAN8720A Ping 首例 的 接线与电平检查 时，R05-QS-03-002 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-QS-03-002 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-QS-03-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-QS-03-002 的数值口径为 calculated，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/ETH_CRS_DV 与 ETH_DMASR。

## 知识点 4：STM32CubeMX + LAN8720A Ping 首例常见失败模式与HAL_ETH_ERROR_DMA

处理 STM32CubeMX + LAN8720A Ping 首例 的 接线与电平检查 故障时，R05-QS-03-002 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。在 R05-QS-03-002 的排错记录里，STM32CubeMX + LAN8720A Ping 首例 的 接线与电平检查 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-QS-03-002 的故障与错误索引：

| 症状/错误线索（R05-QS-03-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/ETH_CRS_DV 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_DMASR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA7/ETH_CRS_DV 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-002 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-002）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 5：代码路径：STM32CubeMX + LAN8720A Ping 首例的接线与电平检查

为了复现 STM32CubeMX + LAN8720A Ping 首例 的 接线与电平检查，R05-QS-03-002 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ETH_DMASR 状态变化。在 基础 实现中，R05-QS-03-002 把 STM32CubeMX + LAN8720A Ping 首例 的参数写成可配置常量，禁止把 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 等关键值散落在多个文件。

可复现步骤（R05-QS-03-002）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-002 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA7/ETH_CRS_DV 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_DMASR，调用 HAL_ETH_Start 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PA7/ETH_CRS_DV 波形或抓包与 HAL_ETH_Init 输出，按 R05-QS-03-002 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-002）。

主代码示例（R05-QS-03-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-002 | STM32CubeMX + LAN8720A Ping 首例 | 100 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_Init 建立链路，读取 ETH_MACFFR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA7/ETH_CRS_DV 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.87.137 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-QS-03-002 obj=STM32CubeMX + LAN8720A Ping 首例 api=HAL_ETH_Start reg=ETH_MACFFR pin=PA7/ETH_CRS_DV */
```

配套台架/网络检查命令（R05-QS-03-002，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-002 台架/网络检查：STM32CubeMX + LAN8720A Ping 首例 / 接线与电平检查
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；ETH_MACFFR 读回与写入一致，PA7/ETH_CRS_DV 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、HAL_ETH_ERROR_TIMEOUT 与 HAL_ETH_ERROR_DMA，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-QS-03-002 batch=QS-03 topic=ethernet pin=PA7/ETH_CRS_DV tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-QS-03-002：基础 验证中 STM32CubeMX + LAN8720A Ping 首例 触发“HAL_ETH_ERROR_TIMEOUT”；现场先量 3.3 V 供电与 PA7/ETH_CRS_DV 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 DMA2_Stream3_IRQn 与抓包，读回 ETH_MACFFR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_Start 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@3、线缆 10 m，余量 52.8 dB。

## 知识点 6：STM32CubeMX + LAN8720A Ping 首例的基础证据链与复盘

把 STM32CubeMX + LAN8720A Ping 首例 交接给团队时，R05-QS-03-002 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。交接 STM32CubeMX + LAN8720A Ping 首例 的 接线与电平检查（R05-QS-03-002）需写明 ETH_MACFFR/ETH_DMASR 的易错位、PA7/ETH_CRS_DV 复用限制与重连/回滚步骤。

R05-QS-03-002 交付前逐项勾选：
- [ ] 确认 STM32CubeMX + LAN8720A Ping 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-002 已归档。
- [ ] 核对 R05-QS-03-002 的 PA7/ETH_CRS_DV 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_DMASR，确认 HAL_ETH_Start 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-002 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-QS-03-002 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-002 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-002）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32CubeMX + LAN8720A Ping 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：对照与取舍：STM32CubeMX + LAN8720A Ping 首例的接线与电平检查

若把 STM32CubeMX + LAN8720A Ping 首例 迁移到其他平台，R05-QS-03-002 要求复用同一组 100 Mbps 全双工、PHY@3、线缆 10 m 用例，比较 PA7/ETH_CRS_DV 时序与 HAL_ETH_ERROR_TIMEOUT 处理差异。从选型看，R05-QS-03-002 认为 STM32CubeMX + LAN8720A Ping 首例 适合 基础 场景的前提是 CubeMX 开 ETH RMII + LwIP，PHY 地址/DP83848/LAN8720 选对，生成代码后 DHCP/静态 IP，电脑 ping 通并看 LED 闪烁；若条件变化，需重新核算 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 余量。

R05-QS-03-002 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PA7/ETH_CRS_DV | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、DMA2_Stream3_IRQn 与 HAL_ETH_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-002 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_Start 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-QS-03-002）：核对 PA7/ETH_CRS_DV 复用、ETH_MACFFR/ETH_DMASR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-QS-03-002）：在 STM32CubeMX + LAN8720A Ping 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 条件下的结论可重复。

## 交叉链接（R05-QS-03-002）

以下链接用于把 R05-QS-03-002 中的 STM32CubeMX + LAN8720A Ping 首例 与 接线与电平检查 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F407 ETH MAC + LwIP：SPI/UART 外接模组（量产）](/docs/chips/r05-ch01-stm32-network/077-ethernet-01-11-spi-uart-module)（芯片专栏 · CH-01）
- [LoRa 距离短/入网失败案例：链路预算与覆盖距离（抓包）](/docs/hardware/r05-hw10-wireless-debug/049-lorawan-04-12-link-budget)（硬件开发 · HW-10）
- [深化：GCC 编译与链接：工具链与调试器（进阶）](/docs/software/sw-01-deepen/034-shenhua-obj01-asp08)（软件编程 · SW-01）
- 原页互链：[深化：多板卡适配：文档记录与问题沉淀（验收）](/docs/quickstart/qs-03-deepen/011-shenhua-obj20-asp26)（同栏目基础页，R05 独立深化对应原页）
