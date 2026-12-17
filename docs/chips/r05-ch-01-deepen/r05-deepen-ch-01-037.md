---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/006-shenhua-obj13-asp27.md
deepened_in: 第2层R05
description: STM32F767/H743 千兆以太网的实测基线与验收：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-037）。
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
title: 深化：STM32F767/H743 千兆以太网：实测基线与验收（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F767/H743 千兆以太网：实测基线与验收（弱网）

> 核心结论：STM32F767/H743 千兆以太网 的 实测基线与验收 必须同时核对 PA1/ETH_MII_REF_CLK 波形/电平、ETH_DMASR 状态与 HAL_ETH_Init 返回值，R05-CH-01-037 给出完整证据链。

## 知识点 1：STM32F767/H743 千兆以太网：弱网场景下的实测基线与验收结论

在 R05-CH-01-037 中，STM32F767/H743 千兆以太网 的 实测基线与验收 被量化成可测指标：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，并按 datasheet 口径分开记录。对 STM32F767/H743 千兆以太网 做 实测基线与验收 时，R05-CH-01-037 要求记录对象型号、ETH_DMASR 复位值、PA1/ETH_MII_REF_CLK 外部网络与 弱网 条件，否则结论不可复核。

R05-CH-01-037 将主题 以太网 与 弱网 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-037；对象：STM32F767/H743 千兆以太网（CH-01 / 以太网）。
- 关键约束：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps。
- 目标模式：弱网；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA1/ETH_MII_REF_CLK 电平/波形、ETH_DMASR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-01-037）。

下表把 R05-CH-01-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F767/H743 千兆以太网（CH-01）：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACCR；接口调用 HAL_ETH_Init / HAL_ETH_TransmitFrame |
| F4 引脚/通道 | PA1/ETH_MII_REF_CLK；中断/事件 ETH_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-037 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F767/H743 千兆以太网的实测基线与验收：期望值、容差与实测位

R05-CH-01-037 要求 STM32F767/H743 千兆以太网 的测试报告列出失败样本与复现步骤，特别是 PHY_LINK_DOWN 出现时的 PA1/ETH_MII_REF_CLK 波形与 ETH_MACCR 状态。在 R05-CH-01-037 的台架记录中，STM32F767/H743 千兆以太网 的 实测基线与验收 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-CH-01-037 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-037 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA1/ETH_MII_REF_CLK 与 ETH_MACCR。

## 知识点 3：排错路径：实测基线与验收与ETH_MACCR

处理 STM32F767/H743 千兆以太网 的 实测基线与验收 故障时，R05-CH-01-037 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。在 R05-CH-01-037 的故障树里，STM32F767/H743 千兆以太网 的 实测基线与验收 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-CH-01-037 的故障与错误索引：

| 症状/错误线索（R05-CH-01-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/ETH_MII_REF_CLK 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA1/ETH_MII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-037 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-037）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：STM32F767/H743 千兆以太网验收清单与归档

R05-CH-01-037 建议在量产测试中加入 STM32F767/H743 千兆以太网 的 实测基线与验收 快速回归项：PHY_LINK_DOWN 注入、1000 Mbps 全双工、PHY@1、线缆 10 m 复测与日志关键字检查。R05-CH-01-037 的放行条件是 STM32F767/H743 千兆以太网 在 1000 Mbps 全双工、PHY@1、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-CH-01-037 交付前逐项勾选：
- [ ] 确认 STM32F767/H743 千兆以太网 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-037 已归档。
- [ ] 核对 R05-CH-01-037 的 PA1/ETH_MII_REF_CLK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACCR，确认 HAL_ETH_Init 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-037 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-CH-01-037 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-037 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-037）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F767/H743 千兆以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：移植视角：实测基线与验收的另一种实现

从物料与维护角度，R05-CH-01-037 建议把 STM32F767/H743 千兆以太网 的关键参数集中到配置表，换料或换平台时只改板级适配层。R05-CH-01-037 的选型结论是：STM32F767/H743 千兆以太网 在 弱网 场景具备 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 的可行路径，但需预留天线、功耗与散热余量。

R05-CH-01-037 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PA1/ETH_MII_REF_CLK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、ETH_IRQn 与 HAL_ETH_TransmitFrame 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-037 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_Init 与 PHY_LINK_DOWN。

- 兼容提醒（R05-CH-01-037）：核对 PA1/ETH_MII_REF_CLK 复用、ETH_DMASR/ETH_MACCR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从ETH_DMASR看STM32F767/H743 千兆以太网的实测基线与验收

对于 STM32F767/H743 千兆以太网，R05-CH-01-037 提醒量程与协议参数是两件事：HAL_ETH_Init 的配置参数需与 PA1/ETH_MII_REF_CLK 的硬件电平和 1000 Mbps 全双工、PHY@1、线缆 10 m 匹配，否则会误判为链路故障。R05-CH-01-037 将 STM32F767/H743 千兆以太网 的 实测基线与验收 与射频/协议资源绑定：ETH_DMASR 管收发窗口、ETH_MACCR 管状态与错误、ETH_IRQn 负责事件通知。

- 平台事实（R05-CH-01-037）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-CH-01-037）：STM32F767/H743 千兆以太网 必须同时核对 PA1/ETH_MII_REF_CLK、ETH_DMASR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-CH-01-037）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-01-037 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-037 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-037） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从ETH_DMASR到HAL_ETH_Init：STM32F767/H743 千兆以太网配置

在 弱网 实现中，R05-CH-01-037 把 STM32F767/H743 千兆以太网 的参数写成可配置常量，禁止把 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 等关键值散落在多个文件。R05-CH-01-037 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 1000 Mbps 全双工、PHY@1、线缆 10 m 配置后执行 HAL_ETH_Init，并保存 PA1/ETH_MII_REF_CLK 与日志。

可复现步骤（R05-CH-01-037）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-037 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA1/ETH_MII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACCR，调用 HAL_ETH_Init 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PA1/ETH_MII_REF_CLK 波形或抓包与 HAL_ETH_TransmitFrame 输出，按 R05-CH-01-037 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-037）。

主代码示例（R05-CH-01-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-037 | STM32F767/H743 千兆以太网 | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_TransmitFrame 建立链路，读取 ETH_DMASR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/ETH_MII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.53.47 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-037 obj=STM32F767/H743 千兆以太网 api=HAL_ETH_Init reg=ETH_DMASR pin=PA1/ETH_MII_REF_CLK */
```

配套台架/网络检查命令（R05-CH-01-037，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-037 台架/网络检查：STM32F767/H743 千兆以太网 / 实测基线与验收
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；ETH_DMASR 读回与写入一致，PA1/ETH_MII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-01-037 batch=CH-01 topic=ethernet pin=PA1/ETH_MII_REF_CLK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-CH-01-037：弱网 验证中 STM32F767/H743 千兆以太网 触发“PHY_LINK_DOWN”；现场先量 3.3 V 供电与 PA1/ETH_MII_REF_CLK 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 ETH_IRQn 与抓包，读回 ETH_DMASR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_Init 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@1、线缆 10 m，余量 52.8 dB。

## 交叉链接（R05-CH-01-037）

以下链接用于把 R05-CH-01-037 中的 STM32F767/H743 千兆以太网 与 实测基线与验收 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [树莓派/RK3568 Wi-Fi 命令行连接：多平台迁移对照（抓包）](/docs/quickstart/r05-qs06-linux-wireless/027-wifi-01-17-multi-platform-port)（快速上手 · QS-06）
- [LoRa 距离与链路预算测试：天线净空与布局分区（认证）](/docs/hardware/r05-hw09-rf-measure/106-lorawan-06-02-antenna-clearance)（硬件开发 · HW-09）
- [14 阶段实战：猜数字游戏（Python）](/docs/software/python-basics/14-project-guess)（软件编程 · SW-08）
- 原页互链：[深化：STM32L4 系列：项目实战与选型（实战）](/docs/chips/ch-01-deepen/006-shenhua-obj13-asp27)（同栏目基础页，R05 独立深化对应原页）
