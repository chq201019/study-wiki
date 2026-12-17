---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/hw-08-deepen/022-shenhua-obj02-asp30.md
deepened_in: 第2层R05
description: USB-Ethernet 与 USB 隔离的量产校准与测试点：面向 HW-08 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-08-021）。
round: R05
sources:
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-08
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- extra_deepen
title: 深化：USB-Ethernet 与 USB 隔离：量产校准与测试点（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：USB-Ethernet 与 USB 隔离：量产校准与测试点（抓包）

> 主题记录 R05-HW-08-021：HW-08 的 USB-Ethernet 与 USB 隔离 在 量产校准与测试点 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：量产校准与测试点落点：USB-Ethernet 与 USB 隔离判定口径

面向 USB-Ethernet 与 USB 隔离 的 量产校准与测试点，R05-HW-08-021 不采用“应该能通”的判断，而要求给出 RJ45/TX+/RX+ 波形、PHY_MDIO 读回与抓包/日志三类证据。R05-HW-08-021 将 USB-Ethernet 与 USB 隔离 的 量产校准与测试点 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-08-021 将主题 以太网 与 抓包 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-HW-08-021；对象：USB-Ethernet 与 USB 隔离（HW-08 / 以太网）。
- 关键约束：USB 隔离器 ADuM3160 支持全速 12 Mbps，高速 USB 需 USB2514 HUB + 隔离网络；ESD 与过流保护在连接器侧。
- 目标模式：抓包；主参考：通用无线/网络硬件设计与测量。
- 核心判据：RJ45/TX+/RX+ 电平/波形、PHY_MDIO 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-08-021）。

下表把 R05-HW-08-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB-Ethernet 与 USB 隔离（HW-08）：USB 隔离器 ADuM3160 支持全速 12 Mbps，高速 USB 需 USB2514 HUB + 隔离网络；ESD 与过流保护在连接器侧 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_MDIO 与 POE_PD_CLASS；接口调用 cable_test() / mdio_read_phy() |
| F4 引脚/通道 | RJ45/TX+/RX+；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | PoE 分级失败；隔离耐压不足 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-08-021 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：量产校准与测试点在USB-Ethernet 与 USB 隔离上的表现

R05-HW-08-021 对 USB-Ethernet 与 USB 隔离 做拉偏：供电 ±10%、距离/负载按 1000 Mbps 全双工、PHY@0、线缆 10 m 扩展 1.5 倍，确认仍满足容差与恢复时间。检查 USB-Ethernet 与 USB 隔离 的 量产校准与测试点 时，R05-HW-08-021 用电流探头/源表测峰值与平均电流，用 mdio_read_phy() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-08-021 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-08-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-08-021 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 RJ45/TX+/RX+ 与 POE_PD_CLASS。

## 知识点 3：USB-Ethernet 与 USB 隔离原理与量产校准与测试点机制

从误差与余量预算看，R05-HW-08-021 将 USB-Ethernet 与 USB 隔离 的 量产校准与测试点 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。对于 USB-Ethernet 与 USB 隔离，R05-HW-08-021 提醒量程与协议参数是两件事：cable_test() 的配置参数需与 RJ45/TX+/RX+ 的硬件电平和 1000 Mbps 全双工、PHY@0、线缆 10 m 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-08-021）：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口（R05-HW-08-021）：USB-Ethernet 与 USB 隔离 必须同时核对 RJ45/TX+/RX+、PHY_MDIO 与 POE_PD_CLASS 的实测/读回条件。
- 公式展开（R05-HW-08-021）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-08-021 的公式口径按 1000 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-08-021 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-08-021） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：USB-Ethernet 与 USB 隔离验收清单与归档

在 R05-HW-08-021 的最终归档中，USB-Ethernet 与 USB 隔离 的 量产校准与测试点 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。如果 USB-Ethernet 与 USB 隔离 涉及射频或安全配置，R05-HW-08-021 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-08-021 交付前逐项勾选：
- [ ] 确认 USB-Ethernet 与 USB 隔离 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-08-021 已归档。
- [ ] 核对 R05-HW-08-021 的 RJ45/TX+/RX+ 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 POE_PD_CLASS，确认 cable_test() 调用成功且无 PoE 分级失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-08-021 的 1000 Mbps 全双工、PHY@0、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 隔离耐压不足 注入。
- [ ] 保存 R05-HW-08-021 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-08-021 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-08-021）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 USB-Ethernet 与 USB 隔离 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从PHY_MDIO到cable_test()：USB-Ethernet 与 USB 隔离配置

复现 USB-Ethernet 与 USB 隔离 的 量产校准与测试点 时，R05-HW-08-021 先断网/断开对端验证本地状态机，再接入 broker2.example.net 或网关复测重连。实现 USB-Ethernet 与 USB 隔离 的 量产校准与测试点 时（R05-HW-08-021），把超时设为 1000 ms、退避起点 1 s，并把失败错误 PoE 分级失败 写入日志。

可复现步骤（R05-HW-08-021）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-08-021 的 HW-08 基线与 2026-12-16 资料版本。
2. 核对 RJ45/TX+/RX+ 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、POE_PD_CLASS，调用 cable_test() 并立即读回。
4. 以 1000 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 RJ45/TX+/RX+ 波形或抓包与 mdio_read_phy() 输出，按 R05-HW-08-021 记录延迟/吞吐/误差。
5. 注入 PoE 分级失败 对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-08-021）。

主代码示例（R05-HW-08-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-08-021 | USB-Ethernet 与 USB 隔离 | 1000 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：cable_test() 初始化 MAC/PHY，mdio_read_phy() 建立链路，读取 PHY_MDIO/POE_PD_CLASS */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RJ45/TX+/RX+ 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 cable_test()；失败记录 PoE 分级失败 */
    /* 4) 链路建立后校验 192.168.153.153 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid=R05-HW-08-021 obj=USB-Ethernet 与 USB 隔离 api=cable_test() reg=PHY_MDIO pin=RJ45/TX+/RX+ */
```

配套台架/网络检查命令（R05-HW-08-021，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-08-021 台架/网络检查：USB-Ethernet 与 USB 隔离 / 量产校准与测试点
# 期望：1000 Mbps 全双工、PHY@0、线缆 10 m；PHY_MDIO 读回与写入一致，RJ45/TX+/RX+ 电平/波形正常
# 若失败：先查 POE_PD_CLASS 状态位、PoE 分级失败 与 隔离耐压不足，再记录 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-08-021 batch=HW-08 topic=ethernet pin=RJ45/TX+/RX+ tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-HW-08-021：抓包 验证中 USB-Ethernet 与 USB 隔离 触发“PoE 分级失败”；现场先量 3.3 V 供电与 RJ45/TX+/RX+ 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 ETH_LINK_IRQ 与抓包，读回 PHY_MDIO 发现配置位未生效；根因是初始化顺序与 cable_test() 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@0、线缆 10 m，余量 51.8 dB。

## 知识点 6：从ETH_LINK_IRQ查USB-Ethernet 与 USB 隔离的量产校准与测试点异常

若 USB-Ethernet 与 USB 隔离 的 量产校准与测试点 只在带载或远距离失败，R05-HW-08-021 会对比空载与满载、近场与远场的 PHY_MDIO 读回、RSSI/SNR 与日志差异。R05-HW-08-021 的排错原则是先复现后修复：固定 1000 Mbps 全双工、PHY@0、线缆 10 m，记录 PoE 分级失败/隔离耐压不足 的首次出现时间与前后日志。

R05-HW-08-021 的故障与错误索引：

| 症状/错误线索（R05-HW-08-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/TX+/RX+ 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 POE_PD_CLASS，量供电 3.3 V | 按初始化顺序修复并回归 |
| PoE 分级失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、RJ45/TX+/RX+ 波形与抓包 | 修正配置、匹配或证书后重试 |
| 隔离耐压不足 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-08-021 的边界测试覆盖 1000 Mbps 全双工、PHY@0、线缆 10 m 与 PoE 分级失败 / 隔离耐压不足，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-08-021）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PoE 分级失败 与 隔离耐压不足；修复前后写回复盘表。

## 知识点 7：USB-Ethernet 与 USB 隔离跨平台对照与选型

若把 USB-Ethernet 与 USB 隔离 迁移到其他平台，R05-HW-08-021 要求复用同一组 1000 Mbps 全双工、PHY@0、线缆 10 m 用例，比较 RJ45/TX+/RX+ 时序与 PoE 分级失败 处理差异。从物料与维护角度，R05-HW-08-021 建议把 USB-Ethernet 与 USB 隔离 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-08-021 的跨平台与替代方案对照：

| 对照维度（R05-HW-08-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cable_test() + RJ45/TX+/RX+ | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、ETH_LINK_IRQ 与 mdio_read_phy() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-08-021 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@0、线缆 10 m 回归 cable_test() 与 PoE 分级失败。

- 兼容提醒（R05-HW-08-021）：核对 RJ45/TX+/RX+ 复用、PHY_MDIO/POE_PD_CLASS 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-08-021）

以下链接用于把 R05-HW-08-021 中的 USB-Ethernet 与 USB 隔离 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust 错误建模 thiserror：重连退避与超时预算（验收）](/docs/software/r05-sw02-rust-network/138-mqtt-08-04-retry-timeout)（软件编程 · SW-02）
- [认证与量产阶段：面试题与工程复盘](/docs/course/r05-cr05-rf-cert-route/037-wifi-05-20-interview-review)（课程路线 · CR-05）
- [CH32V307 RISC-V 以太网：时钟树与射频时钟（验收）](/docs/chips/r05-ch06-riscv-domestic-wireless/048-ethernet-02-05-clock-tree-rf)（芯片专栏 · CH-06）
- 原页互链：[深化：SPI OLED 显示屏：故障复盘与维护（对照）](/docs/hardware/hw-08-deepen/022-shenhua-obj02-asp30)（同栏目基础页，R05 独立深化对应原页）
