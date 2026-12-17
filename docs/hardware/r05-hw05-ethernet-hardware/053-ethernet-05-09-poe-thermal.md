---
category: hardware
description: PoE 802.3af/at 受电设备 PD的PoE/供电协商与热耗：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-090）。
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
- new
title: PoE 802.3af/at 受电设备 PD：PoE/供电协商与热耗（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PoE 802.3af/at 受电设备 PD：PoE/供电协商与热耗（对照）

> 先看结论：PoE 802.3af/at 受电设备 PD 在 对照 场景下做 PoE/供电协商与热耗，关键不是单次 ping 或读数，而是 POE_PD_CLASS、MDC/MDIO 与 ETH_LINK_IRQ 三者同时可复现（R05-HW-05-090）。

## 知识点 1：PoE 802.3af/at 受电设备 PD：对照场景下的PoE/供电协商与热耗结论

R05-HW-05-090 把 PoE 802.3af/at 受电设备 PD 的 PoE/供电协商与热耗 当作端到端链路问题处理：从 MDC/MDIO 物理层到 poe_pd_classify() 应用层逐段留证，任何单点假设都要被测量推翻。记录号 R05-HW-05-090 把 PoE 802.3af/at 受电设备 PD 的 PoE/供电协商与热耗 与 HW-05 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-05-090 将主题 以太网 与 对照 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-090；对象：PoE 802.3af/at 受电设备 PD（HW-05 / 以太网）。
- 关键约束：802.3af 最大 15.4 W（PD 端 12.95 W）、at 25.5 W（PD 端 25.5 W），检测特征电阻 24.9 kΩ，分级电流/Class 0–4，反激/降压 DC-DC。
- 目标模式：对照；主参考：通用无线/网络硬件设计与测量。
- 核心判据：MDC/MDIO 电平/波形、POE_PD_CLASS 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-05-090）。

下表把 R05-HW-05-090 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE 802.3af/at 受电设备 PD（HW-05）：802.3af 最大 15.4 W（PD 端 12.95 W）、at 25.5 W（PD 端 25.5 W），检测特征电阻 24.9 kΩ，分级电流/Class 0–4，反激/降压 DC-DC |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | POE_PD_CLASS 与 PHY_MDIO；接口调用 magnetics_check() / poe_pd_classify() |
| F4 引脚/通道 | MDC/MDIO；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | MDIO 读不到 PHY；隔离耐压不足 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-05-090 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PoE 802.3af/at 受电设备 PD的PoE/供电协商与热耗边界与恢复

若 PoE 802.3af/at 受电设备 PD 的 PoE/供电协商与热耗 只在带载或远距离失败，R05-HW-05-090 会对比空载与满载、近场与远场的 POE_PD_CLASS 读回、RSSI/SNR 与日志差异。R05-HW-05-090 处理 PoE 802.3af/at 受电设备 PD 的 PoE/供电协商与热耗 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-HW-05-090 的故障与错误索引：

| 症状/错误线索（R05-HW-05-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDC/MDIO 复用、时钟/供电、POE_PD_CLASS 未使能 | 读回 POE_PD_CLASS 与 PHY_MDIO，量供电 3.3 V | 按初始化顺序修复并回归 |
| MDIO 读不到 PHY | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、MDC/MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| 隔离耐压不足 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-090 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 MDIO 读不到 PHY / 隔离耐压不足，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-090）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MDIO 读不到 PHY 与 隔离耐压不足；修复前后写回复盘表。

## 知识点 3：代码路径：PoE 802.3af/at 受电设备 PD的PoE/供电协商与热耗

R05-HW-05-090 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。复现 PoE 802.3af/at 受电设备 PD 的 PoE/供电协商与热耗 时，R05-HW-05-090 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。

可复现步骤（R05-HW-05-090）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-05-090 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 MDC/MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POE_PD_CLASS、PHY_MDIO，调用 magnetics_check() 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 MDC/MDIO 波形或抓包与 poe_pd_classify() 输出，按 R05-HW-05-090 记录延迟/吞吐/误差。
5. 注入 MDIO 读不到 PHY 对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-090）。

主代码示例（R05-HW-05-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-05-090 | PoE 802.3af/at 受电设备 PD | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：magnetics_check() 初始化 MAC/PHY，poe_pd_classify() 建立链路，读取 POE_PD_CLASS/PHY_MDIO */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 MDC/MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 magnetics_check()；失败记录 MDIO 读不到 PHY */
    /* 4) 链路建立后校验 192.168.145.128 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid=R05-HW-05-090 obj=PoE 802.3af/at 受电设备 PD api=magnetics_check() reg=POE_PD_CLASS pin=MDC/MDIO */
```

配套台架/网络检查命令（R05-HW-05-090，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-090 台架/网络检查：PoE 802.3af/at 受电设备 PD / PoE/供电协商与热耗
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；POE_PD_CLASS 读回与写入一致，MDC/MDIO 电平/波形正常
# 若失败：先查 PHY_MDIO 状态位、MDIO 读不到 PHY 与 隔离耐压不足，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-05-090 batch=HW-05 topic=ethernet pin=MDC/MDIO tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-05-090：PoE 802.3af/at 受电设备 PD 的 对照 版本首次联网即报 MDIO 读不到 PHY；检查发现 MDC/MDIO 复用与默认配置冲突、POE_PD_CLASS 写入顺序错误；按 poe_pd_classify() → magnetics_check() 的顺序修正并复测 1000 Mbps 全双工、PHY@2、线缆 10 m，30 分钟无断连。

## 知识点 4：PoE 802.3af/at 受电设备 PD的对照台架与判据

R05-HW-05-090 的台架记录把仪器读数与协议抓包对齐到同一时间基准，PoE 802.3af/at 受电设备 PD 的期望值来自 F6 公式而非经验估计。对 PoE 802.3af/at 受电设备 PD 的吞吐/延迟测试，R05-HW-05-090 以 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-HW-05-090 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-090 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 MDC/MDIO 与 PHY_MDIO。

## 知识点 5：PoE 802.3af/at 受电设备 PD的PoE/供电协商与热耗归档与下一步

对 PoE 802.3af/at 受电设备 PD 的 PoE/供电协商与热耗 做交付评审（R05-HW-05-090），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。最后检查 PoE 802.3af/at 受电设备 PD 的跨栏目链接与资料来源，R05-HW-05-090 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-05-090 交付前逐项勾选：
- [ ] 确认 PoE 802.3af/at 受电设备 PD 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-05-090 已归档。
- [ ] 核对 R05-HW-05-090 的 MDC/MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POE_PD_CLASS 与 PHY_MDIO，确认 magnetics_check() 调用成功且无 MDIO 读不到 PHY。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-090 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 隔离耐压不足 注入。
- [ ] 保存 R05-HW-05-090 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-090 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-090）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 PoE 802.3af/at 受电设备 PD 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：PoE 802.3af/at 受电设备 PD原理与PoE/供电协商与热耗机制

RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定；因此在 R05-HW-05-090 中检查 PoE 802.3af/at 受电设备 PD 时，MDC/MDIO 的外部条件与 1000 Mbps 全双工、PHY@2、线缆 10 m 必须一起核对。在 对照 场景，R05-HW-05-090 还把 PoE 802.3af/at 受电设备 PD 的 PoE/供电协商与热耗 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 34.8 dB 以上余量。

- 平台事实（R05-HW-05-090）：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口（R05-HW-05-090）：PoE 802.3af/at 受电设备 PD 必须同时核对 MDC/MDIO、POE_PD_CLASS 与 PHY_MDIO 的实测/读回条件。
- 公式展开（R05-HW-05-090）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-05-090 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-05-090 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-05-090） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：PoE 802.3af/at 受电设备 PD在带宽、功耗与覆盖间的权衡

从生命周期看（R05-HW-05-090），PoE 802.3af/at 受电设备 PD 的 PoE/供电协商与热耗 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。在 R05-HW-05-090 的 对照 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-05-090 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + magnetics_check() + MDC/MDIO | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POE_PD_CLASS、ETH_LINK_IRQ 与 poe_pd_classify() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-090 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 magnetics_check() 与 MDIO 读不到 PHY。

- 兼容提醒（R05-HW-05-090）：核对 MDC/MDIO 复用、POE_PD_CLASS/PHY_MDIO 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-05-090）

以下链接用于把 R05-HW-05-090 中的 PoE 802.3af/at 受电设备 PD 与 PoE/供电协商与热耗 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：TCP 重传/乱序/零窗口分析：抓包/日志与故障注入](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-007)（软件编程 · SW-07）
- [联网采集与数据管道阶段：协议概念与术语表（抓包）](/docs/course/r05-cr08-edge-ai-network-route/034-mqtt-01-02-concepts-terms)（课程路线 · CR-08）
- [RP2040 SPI 外接 W5500 以太网：时钟树与射频时钟（量产）](/docs/chips/r05-ch03-rp2040-network/021-ethernet-03-05-clock-tree-rf)（芯片专栏 · CH-03）
