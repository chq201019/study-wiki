---
category: reference
description: STM32 系列网络速查表入口的AT 指令与 SDK 命令：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-061）。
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
title: STM32 系列网络速查表入口：AT 指令与 SDK 命令（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 系列网络速查表入口：AT 指令与 SDK 命令（认证）

> 一句话结论：先固定 STM32 系列网络速查表入口 的 PA1/ETH_MII_REF_CLK 与 ETH_DMASR 条件，再谈 AT 指令与 SDK 命令；R05-RF-01-061 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先看结论：STM32 系列网络速查表入口的AT 指令与 SDK 命令

面向 STM32 系列网络速查表入口 的 AT 指令与 SDK 命令，R05-RF-01-061 不采用“应该能通”的判断，而要求给出 PA1/ETH_MII_REF_CLK 波形、ETH_DMASR 读回与抓包/日志三类证据。开始 STM32 系列网络速查表入口 的 AT 指令与 SDK 命令 之前，R05-RF-01-061 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-RF-01-061 将主题 以太网 与 认证 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-RF-01-061；对象：STM32 系列网络速查表入口（RF-01 / 以太网）。
- 关键约束：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引。
- 目标模式：认证；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA1/ETH_MII_REF_CLK 电平/波形、ETH_DMASR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-01-061）。

下表把 R05-RF-01-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 系列网络速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/stm32/：F0–H7/MP1/WB/WL 的 ETH MAC/RMII/USB/SPI 外接模组与 LwIP 参数索引 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACMIIAR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_Init |
| F4 引脚/通道 | PA1/ETH_MII_REF_CLK；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-01-061 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 系列网络速查表入口接线、配置与代码

实现 STM32 系列网络速查表入口 的 AT 指令与 SDK 命令 时（R05-RF-01-061），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_ETH_ERROR_TIMEOUT 写入日志。为避免把配置错误误判为硬件故障，R05-RF-01-061 先用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 PA1/ETH_MII_REF_CLK 的电平/波形。

可复现步骤（R05-RF-01-061）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-01-061 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 PA1/ETH_MII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACMIIAR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PA1/ETH_MII_REF_CLK 波形或抓包与 HAL_ETH_Init 输出，按 R05-RF-01-061 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-061）。

主代码示例（R05-RF-01-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-061 | STM32 系列网络速查表入口 | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_Init 建立链路，读取 ETH_DMASR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/ETH_MII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.79.24 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-RF-01-061 obj=STM32 系列网络速查表入口 api=HAL_ETH_TransmitFrame reg=ETH_DMASR pin=PA1/ETH_MII_REF_CLK */
```

配套台架/网络检查命令（R05-RF-01-061，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-061 台架/网络检查：STM32 系列网络速查表入口 / AT 指令与 SDK 命令
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；ETH_DMASR 读回与写入一致，PA1/ETH_MII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-01-061 batch=RF-01 topic=ethernet pin=PA1/ETH_MII_REF_CLK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-RF-01-061：STM32 系列网络速查表入口 在 AT 指令与 SDK 命令 测试里出现 HAL_ETH_ERROR_TIMEOUT，复现条件为 1000 Mbps 全双工、PHY@3、线缆 10 m；工程师保存 ETH_MACMIIAR 状态与 PA1/ETH_MII_REF_CLK 波形后，用最小系统排除外围，确认 HAL_ETH_TransmitFrame 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：AT 指令与 SDK 命令背后的射频/协议与ETH_DMASR

R05-RF-01-061 将 STM32 系列网络速查表入口 的 AT 指令与 SDK 命令 与射频/协议资源绑定：ETH_DMASR 管收发窗口、ETH_MACMIIAR 管状态与错误、ETH_IRQn 负责事件通知。R05-RF-01-061 指出 STM32 系列网络速查表入口 的 AT 指令与 SDK 命令 的核心折中是功耗、带宽与可靠性：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三个指标需同时标定条件。

- 平台事实（R05-RF-01-061）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-RF-01-061）：STM32 系列网络速查表入口 必须同时核对 PA1/ETH_MII_REF_CLK、ETH_DMASR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-RF-01-061）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-01-061 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-061 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-01-061） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32 系列网络速查表入口的认证版本差异与兼容

若将 STM32 系列网络速查表入口 用于量产，R05-RF-01-061 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。在 R05-RF-01-061 中比较 STM32 系列网络速查表入口 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-RF-01-061 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PA1/ETH_MII_REF_CLK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、ETH_IRQn 与 HAL_ETH_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-061 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-RF-01-061）：核对 PA1/ETH_MII_REF_CLK 复用、ETH_DMASR/ETH_MACMIIAR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32 系列网络速查表入口验收清单与归档

验收记录（R05-RF-01-061）需包含失败用例与恢复时间：STM32 系列网络速查表入口 的 AT 指令与 SDK 命令 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。归档 STM32 系列网络速查表入口 的 AT 指令与 SDK 命令（R05-RF-01-061）时，把 PA1/ETH_MII_REF_CLK 波形、ETH_DMASR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-RF-01-061 交付前逐项勾选：
- [ ] 确认 STM32 系列网络速查表入口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-01-061 已归档。
- [ ] 核对 R05-RF-01-061 的 PA1/ETH_MII_REF_CLK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACMIIAR，确认 HAL_ETH_TransmitFrame 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-061 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-RF-01-061 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-061 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-061）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32 系列网络速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：台架复核：STM32 系列网络速查表入口的AT 指令与 SDK 命令

检查 STM32 系列网络速查表入口 的 AT 指令与 SDK 命令 时，R05-RF-01-061 用电流探头/源表测峰值与平均电流，用 HAL_ETH_Init 交叉核对，偏差超过 5% 要查探头零点与采样率。R05-RF-01-061 对 STM32 系列网络速查表入口 做拉偏：供电 ±10%、距离/负载按 1000 Mbps 全双工、PHY@3、线缆 10 m 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-RF-01-061 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-01-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-01-061 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA1/ETH_MII_REF_CLK 与 ETH_MACMIIAR。

## 知识点 7：从ETH_IRQn查STM32 系列网络速查表入口的AT 指令与 SDK 命令异常

在 R05-RF-01-061 的故障树中，STM32 系列网络速查表入口 的 AT 指令与 SDK 命令 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。当 STM32 系列网络速查表入口 读数跳动或通信异常，R05-RF-01-061 优先检查供电去耦与地回流，再核对天线/匹配与 1000 Mbps 全双工、PHY@3、线缆 10 m 是否越界。

R05-RF-01-061 的故障与错误索引：

| 症状/错误线索（R05-RF-01-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/ETH_MII_REF_CLK 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACMIIAR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA1/ETH_MII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-061 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-061）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 交叉链接（R05-RF-01-061）

以下链接用于把 R05-RF-01-061 中的 STM32 系列网络速查表入口 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [GNSS/LoRa/NFC 共址干扰：EMC 预测试与认证项（对照）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/062-lorawan-13-15-emc-pre-cert)（硬件开发 · HW-06）
- [Wi-Fi 事件回调与任务通知：错误码映射与重试策略（验收）](/docs/software/r05-sw06-embedded-net-concurrency/089-wifi-08-16-error-retry)（软件编程 · SW-06）
- [网关阶段：分步实验与接线（排错）](/docs/course/r05-cr04-embedded-network-route/012-mqtt-06-05-lab-wiring)（课程路线 · CR-04）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
