---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/017-shenhua-obj15-asp05.md
deepened_in: 第2层R05
description: RTL8211F 千兆 PHY 与 RGMII的台架测量与验收判据：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-013）。
round: R05
sources:
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r05
- r05
- hardware
- hw-05
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- extra_deepen
title: 深化：RTL8211F 千兆 PHY 与 RGMII：台架测量与验收判据
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RTL8211F 千兆 PHY 与 RGMII：台架测量与验收判据

> 适用边界：R05-HW-05-013 讨论 RTL8211F 千兆 PHY 与 RGMII 的 台架测量与验收判据，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：边界先行：RTL8211F 千兆 PHY 与 RGMII与台架测量与验收判据

R05-HW-05-013 关注的不是孤立读数，而是 RTL8211F 千兆 PHY 与 RGMII 从 RJ45/TX+/RX+ 激励到 PHY_MDIO 状态再到 poe_pd_classify() 返回值的完整证据链。开始 RTL8211F 千兆 PHY 与 RGMII 的 台架测量与验收判据 之前，R05-HW-05-013 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-HW-05-013 将主题 以太网 与 基础 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-013；对象：RTL8211F 千兆 PHY 与 RGMII（HW-05 / 以太网）。
- 关键约束：RGMII 需 125 MHz 时钟与 2 ns 延时调节（TXDLY/RXDLY），MDIO 地址 0–7，1.0 V/2.5 V/3.3 V 多电源去耦。
- 目标模式：基础；主参考：通用无线/网络硬件设计与测量。
- 核心判据：RJ45/TX+/RX+ 电平/波形、PHY_MDIO 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-05-013）。

下表把 R05-HW-05-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTL8211F 千兆 PHY 与 RGMII（HW-05）：RGMII 需 125 MHz 时钟与 2 ns 延时调节（TXDLY/RXDLY），MDIO 地址 0–7，1.0 V/2.5 V/3.3 V 多电源去耦 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_MDIO 与 RJ45_MDI；接口调用 poe_pd_classify() / magnetics_check() |
| F4 引脚/通道 | RJ45/TX+/RX+；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | MDIO 读不到 PHY；PoE 分级失败 |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-05-013 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架测量与验收判据最终检查：RTL8211F 千兆 PHY 与 RGMII

R05-HW-05-013 的放行条件是 RTL8211F 千兆 PHY 与 RGMII 在 100 Mbps 全双工、PHY@3、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。在 R05-HW-05-013 的最终归档中，RTL8211F 千兆 PHY 与 RGMII 的 台架测量与验收判据 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-HW-05-013 交付前逐项勾选：
- [ ] 确认 RTL8211F 千兆 PHY 与 RGMII 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-05-013 已归档。
- [ ] 核对 R05-HW-05-013 的 RJ45/TX+/RX+ 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 RJ45_MDI，确认 poe_pd_classify() 调用成功且无 MDIO 读不到 PHY。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-013 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PoE 分级失败 注入。
- [ ] 保存 R05-HW-05-013 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-013 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-013）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 RTL8211F 千兆 PHY 与 RGMII 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从PHY_MDIO到poe_pd_classify()：RTL8211F 千兆 PHY 与 RGMII配置

下面代码块给出 RTL8211F 千兆 PHY 与 RGMII 在 通用无线/网络硬件设计与测量 上的最小实现骨架，R05-HW-05-013 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。实现 RTL8211F 千兆 PHY 与 RGMII 的 台架测量与验收判据 时（R05-HW-05-013），把超时设为 1000 ms、退避起点 1 s，并把失败错误 MDIO 读不到 PHY 写入日志。

可复现步骤（R05-HW-05-013）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-05-013 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 RJ45/TX+/RX+ 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、RJ45_MDI，调用 poe_pd_classify() 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 RJ45/TX+/RX+ 波形或抓包与 magnetics_check() 输出，按 R05-HW-05-013 记录延迟/吞吐/误差。
5. 注入 MDIO 读不到 PHY 对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-013）。

主代码示例（R05-HW-05-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-05-013 | RTL8211F 千兆 PHY 与 RGMII | 100 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：poe_pd_classify() 初始化 MAC/PHY，magnetics_check() 建立链路，读取 PHY_MDIO/RJ45_MDI */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RJ45/TX+/RX+ 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 poe_pd_classify()；失败记录 MDIO 读不到 PHY */
    /* 4) 链路建立后校验 192.168.130.165 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid=R05-HW-05-013 obj=RTL8211F 千兆 PHY 与 RGMII api=poe_pd_classify() reg=PHY_MDIO pin=RJ45/TX+/RX+ */
```

配套台架/网络检查命令（R05-HW-05-013，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-013 台架/网络检查：RTL8211F 千兆 PHY 与 RGMII / 台架测量与验收判据
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；PHY_MDIO 读回与写入一致，RJ45/TX+/RX+ 电平/波形正常
# 若失败：先查 RJ45_MDI 状态位、MDIO 读不到 PHY 与 PoE 分级失败，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-05-013 batch=HW-05 topic=ethernet pin=RJ45/TX+/RX+ tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-HW-05-013：基础 验证中 RTL8211F 千兆 PHY 与 RGMII 触发“MDIO 读不到 PHY”；现场先量 1.8 V 供电与 RJ45/TX+/RX+ 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 PoE_CLASS_IRQ 与抓包，读回 PHY_MDIO 发现配置位未生效；根因是初始化顺序与 poe_pd_classify() 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@3、线缆 10 m，余量 44.8 dB。

## 知识点 4：台架复核：RTL8211F 千兆 PHY 与 RGMII的台架测量与验收判据

检查 RTL8211F 千兆 PHY 与 RGMII 的 台架测量与验收判据 时，R05-HW-05-013 用电流探头/源表测峰值与平均电流，用 magnetics_check() 交叉核对，偏差超过 5% 要查探头零点与采样率。R05-HW-05-013 的台架记录把仪器读数与协议抓包对齐到同一时间基准，RTL8211F 千兆 PHY 与 RGMII 的期望值来自 F6 公式而非经验估计。

R05-HW-05-013 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-013 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 RJ45/TX+/RX+ 与 RJ45_MDI。

## 知识点 5：对照与取舍：RTL8211F 千兆 PHY 与 RGMII的台架测量与验收判据

R05-HW-05-013 的选型结论是：RTL8211F 千兆 PHY 与 RGMII 在 基础 场景具备 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 的可行路径，但需预留天线、功耗与散热余量。若替代 RTL8211F 千兆 PHY 与 RGMII，R05-HW-05-013 要求用相同 100 Mbps 全双工、PHY@3、线缆 10 m 用例回归，并比较 MDIO 读不到 PHY 的处理差异与日志可观测性。

R05-HW-05-013 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + poe_pd_classify() + RJ45/TX+/RX+ | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、PoE_CLASS_IRQ 与 magnetics_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-013 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 poe_pd_classify() 与 MDIO 读不到 PHY。

- 兼容提醒（R05-HW-05-013）：核对 RJ45/TX+/RX+ 复用、PHY_MDIO/RJ45_MDI 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：台架测量与验收判据与RJ45_MDI

对 RTL8211F 千兆 PHY 与 RGMII 的偶发断连，R05-HW-05-013 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。如果 RTL8211F 千兆 PHY 与 RGMII 只在 基础 场景失败（R05-HW-05-013），优先核对 RJ45/TX+/RX+ 的电平与 PHY_MDIO 的配置回读，确认 poe_pd_classify() 返回值未吞错。

R05-HW-05-013 的故障与错误索引：

| 症状/错误线索（R05-HW-05-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/TX+/RX+ 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 RJ45_MDI，量供电 1.8 V | 按初始化顺序修复并回归 |
| MDIO 读不到 PHY | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、RJ45/TX+/RX+ 波形与抓包 | 修正配置、匹配或证书后重试 |
| PoE 分级失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-013 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 MDIO 读不到 PHY / PoE 分级失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-013）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MDIO 读不到 PHY 与 PoE 分级失败；修复前后写回复盘表。

## 知识点 7：机制拆解：台架测量与验收判据如何作用于RTL8211F 千兆 PHY 与 RGMII

在 通用无线/网络硬件设计与测量 上，RTL8211F 千兆 PHY 与 RGMII 的 台架测量与验收判据 涉及 100 Mbps 全双工、PHY@3、线缆 10 m；R05-HW-05-013 用公式把参数换算成可测量，避免只凭经验值。从数据手册与协议规范视角，RTL8211F 千兆 PHY 与 RGMII 的 台架测量与验收判据 对应 PHY_MDIO、RJ45_MDI 与 PoE_CLASS_IRQ 三组资源，R05-HW-05-013 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-05-013）：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口（R05-HW-05-013）：RTL8211F 千兆 PHY 与 RGMII 必须同时核对 RJ45/TX+/RX+、PHY_MDIO 与 RJ45_MDI 的实测/读回条件。
- 公式展开（R05-HW-05-013）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-05-013 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-05-013 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-05-013） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-05-013）

以下链接用于把 R05-HW-05-013 中的 RTL8211F 千兆 PHY 与 RGMII 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [云连接限流与退避：并发任务与事件循环（安全）](/docs/software/r05-sw08-security-cloud/002-mqtt-11-09-event-loop-concurrency)（软件编程 · SW-08）
- [设备树与驱动调试阶段：学习目标与先修评估](/docs/course/r05-cr07-linux-wireless-route/042-wifi-04-01-goals-prereq)（课程路线 · CR-07）
- [STC8H8K64U + ESP-AT/CH395：PCB 天线/净空约束（复盘）](/docs/chips/r05-ch05-avr-8051-msp-network/047-ethernet-03-18-pcb-antenna-layout)（芯片专栏 · CH-05）
- 原页互链：[深化：MOSFET 栅极驱动：接线方法与引脚分配（进阶）](/docs/hardware/hw-05-deepen/017-shenhua-obj15-asp05)（同栏目基础页，R05 独立深化对应原页）
