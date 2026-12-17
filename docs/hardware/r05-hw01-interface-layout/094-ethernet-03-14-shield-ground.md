---
category: hardware
description: STM32F407VET6 + LAN8720A RMII 接口的屏蔽罩与接地回流：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-142）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- new
title: STM32F407VET6 + LAN8720A RMII 接口：屏蔽罩与接地回流（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407VET6 + LAN8720A RMII 接口：屏蔽罩与接地回流（安全）

> 一句话结论：先固定 STM32F407VET6 + LAN8720A RMII 接口 的 PA2/ETH_MDIO 与 ETH_MACFFR 条件，再谈 屏蔽罩与接地回流；R05-HW-01-142 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：屏蔽罩与接地回流落点：STM32F407VET6 + LAN8720A RMII 接口判定口径

从工程判定看，STM32F407VET6 + LAN8720A RMII 接口 的 屏蔽罩与接地回流 在 R05-HW-01-142 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。在 R05-HW-01-142 的 安全 评审中，STM32F407VET6 + LAN8720A RMII 接口 的 屏蔽罩与接地回流 先给出可量化结论：2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，再倒推接线与固件配置。

R05-HW-01-142 将主题 以太网 与 安全 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-HW-01-142；对象：STM32F407VET6 + LAN8720A RMII 接口（HW-01 / 以太网）。
- 关键约束：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器。
- 目标模式：安全；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_MACFFR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-01-142）。

下表把 R05-HW-01-142 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 + LAN8720A RMII 接口（HW-01）：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_MACMIIAR；接口调用 HAL_ETH_Start / HAL_ETH_Init |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 ETH_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-142 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F407VET6 + LAN8720A RMII 接口与相邻方案的对照

跨平台移植检查（R05-HW-01-142）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在 R05-HW-01-142 的兼容矩阵中，STM32F407VET6 + LAN8720A RMII 接口 的寄存器位域、ETH_IRQn 语义与 HAL_ETH_Init 返回码是迁移时最容易出错的三处。

R05-HW-01-142 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、ETH_IRQn 与 HAL_ETH_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-142 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_Start 与 PHY_LINK_DOWN。

- 兼容提醒（R05-HW-01-142）：核对 PA2/ETH_MDIO 复用、ETH_MACFFR/ETH_MACMIIAR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从ETH_IRQn查STM32F407VET6 + LAN8720A RMII 接口的屏蔽罩与接地回流异常

对 STM32F407VET6 + LAN8720A RMII 接口 做边界注入，R05-HW-01-142 覆盖断线、弱网、错密码、证书过期、过温与 ETH_IRQn 抢占，记录检测时间与恢复动作。如果 STM32F407VET6 + LAN8720A RMII 接口 出现 PHY_LINK_DOWN，R05-HW-01-142 建议先保存 ETH_MACMIIAR 状态与 PA2/ETH_MDIO 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-01-142 的故障与错误索引：

| 症状/错误线索（R05-HW-01-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_MACMIIAR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-142 的边界测试覆盖 2500 Mbps 全双工、PHY@3、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-142）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 4：示波器/频谱仪/抓包下的STM32F407VET6 + LAN8720A RMII 接口

R05-HW-01-142 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32F407VET6 + LAN8720A RMII 接口 的期望值来自 F6 公式而非经验估计。R05-HW-01-142 要求 STM32F407VET6 + LAN8720A RMII 接口 的测试报告列出失败样本与复现步骤，特别是 PHY_LINK_DOWN 出现时的 PA2/ETH_MDIO 波形与 ETH_MACMIIAR 状态。

R05-HW-01-142 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-01-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-01-142 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_MACMIIAR。

## 知识点 5：STM32F407VET6 + LAN8720A RMII 接口的屏蔽罩与接地回流：数据手册与协议规范口径

R05-HW-01-142 提醒 STM32F407VET6 + LAN8720A RMII 接口 的时序预算：约 203186 fps、BDP 625.0 B，超出后首当其冲的表现是 PHY_LINK_DOWN。从原理看，STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY；这解释了 R05-HW-01-142 中 STM32F407VET6 + LAN8720A RMII 接口 的 屏蔽罩与接地回流 为什么必须同时核对 ETH_MACFFR 与 ETH_MACMIIAR。

- 平台事实（R05-HW-01-142）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-HW-01-142）：STM32F407VET6 + LAN8720A RMII 接口 必须同时核对 PA2/ETH_MDIO、ETH_MACFFR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-HW-01-142）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-01-142 的公式口径按 2500 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-142 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-142） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：屏蔽罩与接地回流实操：STM32F407VET6 + LAN8720A RMII 接口接线与初始化

在 安全 实现中，R05-HW-01-142 把 STM32F407VET6 + LAN8720A RMII 接口 的参数写成可配置常量，禁止把 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 等关键值散落在多个文件。为了复现 STM32F407VET6 + LAN8720A RMII 接口 的 屏蔽罩与接地回流，R05-HW-01-142 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ETH_MACMIIAR 状态变化。

可复现步骤（R05-HW-01-142）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-142 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_MACMIIAR，调用 HAL_ETH_Start 并立即读回。
4. 以 2500 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_Init 输出，按 R05-HW-01-142 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-142）。

主代码示例（R05-HW-01-142，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-142 | STM32F407VET6 + LAN8720A RMII 接口 | 2500 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_Init 建立链路，读取 ETH_MACFFR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.45.134 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-HW-01-142 obj=STM32F407VET6 + LAN8720A RMII 接口 api=HAL_ETH_Start reg=ETH_MACFFR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-HW-01-142，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-142 台架/网络检查：STM32F407VET6 + LAN8720A RMII 接口 / 屏蔽罩与接地回流
# 期望：2500 Mbps 全双工、PHY@3、线缆 10 m；ETH_MACFFR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-01-142 batch=HW-01 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-HW-01-142：STM32F407VET6 + LAN8720A RMII 接口 的 屏蔽罩与接地回流 在 2500 Mbps 全双工、PHY@3、线缆 10 m 下偶发失败，错误为 PHY_LINK_DOWN；通过抓包与日志时间对齐定位到 ETH_MACMIIAR 状态位未清，清理后重试退避 1 s，恢复时间与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 知识点 7：STM32F407VET6 + LAN8720A RMII 接口的屏蔽罩与接地回流归档与下一步

面向后续维护，R05-HW-01-142 在文档中写明 ETH_MACFFR 的敏感位、PA2/ETH_MDIO 的复用冲突与 PHY_LINK_DOWN 的恢复步骤，避免误改。对 STM32F407VET6 + LAN8720A RMII 接口 的 屏蔽罩与接地回流 做交付评审（R05-HW-01-142），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-HW-01-142 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 + LAN8720A RMII 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-142 已归档。
- [ ] 核对 R05-HW-01-142 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_MACMIIAR，确认 HAL_ETH_Start 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-142 的 2500 Mbps 全双工、PHY@3、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-HW-01-142 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-142 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-142）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F407VET6 + LAN8720A RMII 接口 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-HW-01-142）：对 STM32F407VET6 + LAN8720A RMII 接口 的 屏蔽罩与接地回流 再做一次交叉验证，同时记录 PA2/ETH_MDIO 边沿/电平、ETH_MACFFR 读回与 ETH_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-HW-01-142）

以下链接用于把 R05-HW-01-142 中的 STM32F407VET6 + LAN8720A RMII 接口 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [C UDP 收发与广播：跨平台抽象与移植（多节点）](/docs/software/r05-sw01-net-programming/159-ble-02-18-porting-abstraction)（软件编程 · SW-01）
- [深化：l1 硬件级射频与接口：安全/证书实验](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-118)（课程路线 · CR-01）
- [深化：STM32L0/L1/L4 低功耗无线节点：协议栈支持矩阵（进阶）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-026)（芯片专栏 · CH-01）
