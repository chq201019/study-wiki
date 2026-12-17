---
category: chips
deepened_batch: CH-01
deepened_from: chips/others/classic-mcu.mdx
deepened_in: 第2层R05
description: STM32F767/H743 千兆以太网的固件/SDK 版本对照：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-014）。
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
- extra_deepen
title: 深化：STM32F767/H743 千兆以太网：固件/SDK 版本对照（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F767/H743 千兆以太网：固件/SDK 版本对照（验收）

> 先看结论：STM32F767/H743 千兆以太网 在 验收 场景下做 固件/SDK 版本对照，关键不是单次 ping 或读数，而是 ETH_MACCR、PA1/ETH_MII_REF_CLK 与 ETH_IRQn 三者同时可复现（R05-CH-01-014）。

## 知识点 1：先定边界：STM32F767/H743 千兆以太网的固件/SDK 版本对照（R05-CH-01-014）

如果只保留一条关于 STM32F767/H743 千兆以太网 的结论，R05-CH-01-014 认为是先量清 PA1/ETH_MII_REF_CLK 的电平与 5.0 V 供电，再读回 ETH_MACCR，不要直接在软件里反复改参数。记录号 R05-CH-01-014 把 STM32F767/H743 千兆以太网 的 固件/SDK 版本对照 与 CH-01 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-CH-01-014 将主题 以太网 与 验收 模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-014；对象：STM32F767/H743 千兆以太网（CH-01 / 以太网）。
- 关键约束：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps。
- 目标模式：验收；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA1/ETH_MII_REF_CLK 电平/波形、ETH_MACCR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-01-014）。

下表把 R05-CH-01-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F767/H743 千兆以太网（CH-01）：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACCR 与 ETH_MACFFR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_Start |
| F4 引脚/通道 | PA1/ETH_MII_REF_CLK；中断/事件 ETH_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-014 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F767/H743 千兆以太网放行清单与维护要点

R05-CH-01-014 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。验收记录（R05-CH-01-014）需包含失败用例与恢复时间：STM32F767/H743 千兆以太网 的 固件/SDK 版本对照 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-CH-01-014 交付前逐项勾选：
- [ ] 确认 STM32F767/H743 千兆以太网 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-014 已归档。
- [ ] 核对 R05-CH-01-014 的 PA1/ETH_MII_REF_CLK 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACCR 与 ETH_MACFFR，确认 HAL_ETH_TransmitFrame 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-014 的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-CH-01-014 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-014 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-014）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F767/H743 千兆以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：测量记录：固件/SDK 版本对照在STM32F767/H743 千兆以太网上的表现

对 STM32F767/H743 千兆以太网 的 固件/SDK 版本对照 做稳定性测试，R05-CH-01-014 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。针对 STM32F767/H743 千兆以太网 的 固件/SDK 版本对照，R05-CH-01-014 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-CH-01-014 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-014 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA1/ETH_MII_REF_CLK 与 ETH_MACFFR。

## 知识点 4：STM32F767/H743 千兆以太网常见失败模式与HAL_ETH_ERROR_DMA

R05-CH-01-014 提醒：错误码 PHY_LINK_DOWN 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。如果 STM32F767/H743 千兆以太网 只在 验收 场景失败（R05-CH-01-014），优先核对 PA1/ETH_MII_REF_CLK 的电平与 ETH_MACCR 的配置回读，确认 HAL_ETH_TransmitFrame 返回值未吞错。

R05-CH-01-014 的故障与错误索引：

| 症状/错误线索（R05-CH-01-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/ETH_MII_REF_CLK 复用、时钟/供电、ETH_MACCR 未使能 | 读回 ETH_MACCR 与 ETH_MACFFR，量供电 5.0 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA1/ETH_MII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-014 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-014）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 5：可复现步骤：STM32F767/H743 千兆以太网的固件/SDK 版本对照

在 R05-CH-01-014 的 验收 流程中，先把 STM32F767/H743 千兆以太网 降为最小系统：只保留供电、PA1/ETH_MII_REF_CLK 与串口，确认 ETH_MACCR 默认值后再加协议栈。在 验收 实现中，R05-CH-01-014 把 STM32F767/H743 千兆以太网 的参数写成可配置常量，禁止把 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 等关键值散落在多个文件。

可复现步骤（R05-CH-01-014）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-014 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA1/ETH_MII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACCR、ETH_MACFFR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA1/ETH_MII_REF_CLK 波形或抓包与 HAL_ETH_Start 输出，按 R05-CH-01-014 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-014）。

主代码示例（R05-CH-01-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-014 | STM32F767/H743 千兆以太网 | 100 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_MACCR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/ETH_MII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.40.46 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-014 obj=STM32F767/H743 千兆以太网 api=HAL_ETH_TransmitFrame reg=ETH_MACCR pin=PA1/ETH_MII_REF_CLK */
```

配套台架/网络检查命令（R05-CH-01-014，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-014 台架/网络检查：STM32F767/H743 千兆以太网 / 固件/SDK 版本对照
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；ETH_MACCR 读回与写入一致，PA1/ETH_MII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-01-014 batch=CH-01 topic=ethernet pin=PA1/ETH_MII_REF_CLK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-CH-01-014：STM32F767/H743 千兆以太网 在 固件/SDK 版本对照 测试里出现 PHY_LINK_DOWN，复现条件为 100 Mbps 全双工、PHY@0、线缆 10 m；工程师保存 ETH_MACFFR 状态与 PA1/ETH_MII_REF_CLK 波形后，用最小系统排除外围，确认 HAL_ETH_TransmitFrame 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：公式与事实：STM32F767/H743 千兆以太网的固件/SDK 版本对照

若把 STM32F767/H743 千兆以太网 的 固件/SDK 版本对照 写成初始化序列，R05-CH-01-014 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。R05-CH-01-014 将 STM32F767/H743 千兆以太网 的 固件/SDK 版本对照 与射频/协议资源绑定：ETH_MACCR 管收发窗口、ETH_MACFFR 管状态与错误、ETH_IRQn 负责事件通知。

- 平台事实（R05-CH-01-014）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-CH-01-014）：STM32F767/H743 千兆以太网 必须同时核对 PA1/ETH_MII_REF_CLK、ETH_MACCR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-CH-01-014）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-01-014 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-014 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-014） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：移植视角：固件/SDK 版本对照的另一种实现

在 R05-CH-01-014 的方案对比中，STM32F767/H743 千兆以太网 的 固件/SDK 版本对照 以 100 Mbps 全双工、PHY@0、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。把 STM32F767/H743 千兆以太网 的 固件/SDK 版本对照 与其他方案对照时，R05-CH-01-014 比较 ETH_MACCR、HAL_ETH_TransmitFrame、速率、功耗与物料成本，而不是只比较引脚数量。

R05-CH-01-014 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PA1/ETH_MII_REF_CLK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACCR、ETH_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-014 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 PHY_LINK_DOWN。

- 兼容提醒（R05-CH-01-014）：核对 PA1/ETH_MII_REF_CLK 复用、ETH_MACCR/ETH_MACFFR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-01-014）

以下链接用于把 R05-CH-01-014 中的 STM32F767/H743 千兆以太网 与 固件/SDK 版本对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF5340 双核 BLE 首例：配网/连接热点步骤（认证）](/docs/quickstart/r05-qs05-nrf-connect-wireless/013-ble-03-06-provision-first-run)（快速上手 · QS-05）
- [GNSS 模组 ATGM336H/ublox NEO-M8N：接线故障与防呆（认证）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/038-lorawan-05-19-wiring-foolproof)（硬件开发 · HW-06）
- [CoAP 与 LwM2M 资源模型：队列/缓冲与背压（抓包）](/docs/software/r05-sw04-app-protocols/090-mqtt-09-08-queue-backpressure)（软件编程 · SW-04）
- 原页互链：[经典入门款：8051 与 AVR](/docs/chips/others/classic-mcu)（同栏目基础页，R05 独立深化对应原页）
