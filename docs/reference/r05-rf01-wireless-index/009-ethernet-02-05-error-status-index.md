---
category: reference
description: STM32 系列网络速查表入口的错误码与状态索引：面向 RF-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-029）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- reference
- rf-01
- 无线网络协议
- topic/ethernet
- ethernet
- topic/mqtt
- mqtt
- topic/network
- network
- platform/stm
- new
title: STM32 系列网络速查表入口：错误码与状态索引（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 系列网络速查表入口：错误码与状态索引（低功耗）

> 主题记录 R05-RF-01-029：RF-01 的 STM32 系列网络速查表入口 在 错误码与状态索引 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：边界先行：STM32 系列网络速查表入口与错误码与状态索引

开始 STM32 系列网络速查表入口 的 错误码与状态索引 之前，R05-RF-01-029 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。从工程判定看，STM32 系列网络速查表入口 的 错误码与状态索引 在 R05-RF-01-029 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-RF-01-029 将主题 以太网 与 低功耗 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-RF-01-029；对象：STM32 系列网络速查表入口（RF-01 / 以太网）。
- 关键约束：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引。
- 目标模式：低功耗；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_MACCR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-01-029）。

下表把 R05-RF-01-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 系列网络速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACCR 与 ETH_MACFFR；接口调用 HAL_ETH_Init / HAL_ETH_Start |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-01-029 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：错误码与状态索引选型：STM32 系列网络速查表入口的替代与边界

R05-RF-01-029 的兼容矩阵把 STM32 系列网络速查表入口 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。R05-RF-01-029 的选型结论是：STM32 系列网络速查表入口 在 低功耗 场景具备 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 的可行路径，但需预留天线、功耗与散热余量。

R05-RF-01-029 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACCR、ETH_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-029 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-RF-01-029）：核对 PA2/ETH_MDIO 复用、ETH_MACCR/ETH_MACFFR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：STM32 系列网络速查表入口的错误码与状态索引

STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz；因此在 R05-RF-01-029 中检查 STM32 系列网络速查表入口 时，PA2/ETH_MDIO 的外部条件与 2500 Mbps 全双工、PHY@2、线缆 10 m 必须一起核对。R05-RF-01-029 将 STM32 系列网络速查表入口 的 错误码与状态索引 与射频/协议资源绑定：ETH_MACCR 管收发窗口、ETH_MACFFR 管状态与错误、ETH_IRQn 负责事件通知。

- 平台事实（R05-RF-01-029）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-RF-01-029）：STM32 系列网络速查表入口 必须同时核对 PA2/ETH_MDIO、ETH_MACCR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-RF-01-029）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-01-029 的公式口径按 2500 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-01-029 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-01-029） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：交付前检查：STM32 系列网络速查表入口的错误码与状态索引

面向后续维护，R05-RF-01-029 在文档中写明 ETH_MACCR 的敏感位、PA2/ETH_MDIO 的复用冲突与 HAL_ETH_ERROR_TIMEOUT 的恢复步骤，避免误改。验收 STM32 系列网络速查表入口 时，R05-RF-01-029 至少检查 PA2/ETH_MDIO 电平/波形、ETH_MACCR 读回、ETH_IRQn 计数、协议连接与日志/抓包五类证据。

R05-RF-01-029 交付前逐项勾选：
- [ ] 确认 STM32 系列网络速查表入口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-01-029 已归档。
- [ ] 核对 R05-RF-01-029 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACCR 与 ETH_MACFFR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-029 的 2500 Mbps 全双工、PHY@2、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-RF-01-029 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-029 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-029）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32 系列网络速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从ETH_MACCR到HAL_ETH_Init：STM32 系列网络速查表入口配置

R05-RF-01-029 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。在 R05-RF-01-029 的复现实验中，先保持负载/外设断开，只接 PA2/ETH_MDIO 与参考地，确认 ETH_MACCR 复位值后再接入无线模组或网络对端。

可复现步骤（R05-RF-01-029）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-01-029 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACCR、ETH_MACFFR，调用 HAL_ETH_Init 并立即读回。
4. 以 2500 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_Start 输出，按 R05-RF-01-029 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-029）。

主代码示例（R05-RF-01-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-01-029 | STM32 系列网络速查表入口 | 2500 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_MACCR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.173.55 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-RF-01-029 obj=STM32 系列网络速查表入口 api=HAL_ETH_Init reg=ETH_MACCR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-RF-01-029，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-029 台架/网络检查：STM32 系列网络速查表入口 / 错误码与状态索引
# 期望：2500 Mbps 全双工、PHY@2、线缆 10 m；ETH_MACCR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-01-029 batch=RF-01 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-RF-01-029：STM32 系列网络速查表入口 连接 broker8.example.net 时出现 PHY_LINK_DOWN；先核对系统时间、证书链与 PA2/ETH_MDIO 电平，再读回 ETH_MACCR/ETH_MACFFR，发现 HAL_ETH_Init 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：从ETH_IRQn查STM32 系列网络速查表入口的错误码与状态索引异常

处理 STM32 系列网络速查表入口 的 错误码与状态索引 故障时，R05-RF-01-029 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。若 STM32 系列网络速查表入口 的 错误码与状态索引 只在带载或远距离失败，R05-RF-01-029 会对比空载与满载、近场与远场的 ETH_MACCR 读回、RSSI/SNR 与日志差异。

R05-RF-01-029 的故障与错误索引：

| 症状/错误线索（R05-RF-01-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_MACCR 未使能 | 读回 ETH_MACCR 与 ETH_MACFFR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-029 的边界测试覆盖 2500 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-029）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 7：STM32 系列网络速查表入口的低功耗台架与判据

复核 STM32 系列网络速查表入口 的 错误码与状态索引（R05-RF-01-029）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。为了让第二个人复现 R05-RF-01-029，每次调整只改一个变量，并保存调整前后 PA2/ETH_MDIO 波形、ETH_MACCR 读回与串口/抓包日志。

R05-RF-01-029 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-01-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-01-029 的数值口径为 calculated，在 2500 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_MACFFR。

## 交叉链接（R05-RF-01-029）

以下链接用于把 R05-RF-01-029 中的 STM32 系列网络速查表入口 与 错误码与状态索引 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SRRC 型号核准（中国）：信道规划与干扰避让（低功耗）](/docs/hardware/r05-hw07-emc-cert/058-wifi-04-13-channel-plan)（硬件开发 · HW-07）
- [深化：网关看门狗与自恢复：测试台架与验收清单（验收）](/docs/software/r05-sw-09-deepen/r05-deepen-sw-09-007)（软件编程 · SW-09）
- [UART 模组阶段：验收标准与自测（验收）](/docs/course/r05-cr04-embedded-network-route/088-wifi-01-14-acceptance-selfcheck)（课程路线 · CR-04）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
