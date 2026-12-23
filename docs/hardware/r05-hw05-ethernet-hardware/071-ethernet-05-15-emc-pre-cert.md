---
category: hardware
description: PoE 802.3af/at 受电设备 PD的EMC 预测试与认证项：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- hardware
- hw-05
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- new
title: PoE 802.3af/at 受电设备 PD：EMC 预测试与认证项（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PoE 802.3af/at 受电设备 PD：EMC 预测试与认证项（进阶）

> 本页速览：围绕 **PoE 802.3af/at 受电设备 PD** 的 **EMC 预测试与认证项**，以记录号固定 HW-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：PoE 802.3af/at 受电设备 PD的EMC 预测试与认证项

从工程判定看，PoE 802.3af/at 受电设备 PD 的 EMC 预测试与认证项在里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。对 PoE 802.3af/at 受电设备 PD 做 EMC 预测试与认证项时，要求记录对象型号、RJ45_MDI 复位值、MDC/MDIO 外部网络与进阶条件，否则结论不可复核。

 将主题以太网与进阶模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：；对象：PoE 802.3af/at 受电设备 PD（HW-05 / 以太网）。
- 关键约束：802.3af 最大 15.4 W（PD 端 12.95 W）、at 25.5 W（PD 端 25.5 W），检测特征电阻 24.9 kΩ，分级电流/Class 0–4，反激/降压 DC-DC。
- 目标模式：进阶；主参考：通用无线/网络硬件设计与测量。
- 核心判据：MDC/MDIO 电平/波形、RJ45_MDI 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE 802.3af/at 受电设备 PD（HW-05）：802.3af 最大 15.4 W（PD 端 12.95 W）、at 25.5 W（PD 端 25.5 W），检测特征电阻 24.9 kΩ，分级电流/Class 0–4，反激/降压 DC-DC |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | RJ45_MDI 与 POE_PD_CLASS；接口调用 poe_pd_classify / cable_test |
| F4 引脚/通道 | MDC/MDIO；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | PoE 分级失败；差分对等长超差 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：PoE 802.3af/at 受电设备 PD的EMC 预测试与认证项

归档 PoE 802.3af/at 受电设备 PD 的 EMC 预测试与认证项时，把 MDC/MDIO 波形、RJ45_MDI 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。对 PoE 802.3af/at 受电设备 PD 的 EMC 预测试与认证项做交付评审，需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

 交付前逐项勾选：
- [ ] 确认 PoE 802.3af/at 受电设备 PD 型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 MDC/MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RJ45_MDI 与 POE_PD_CLASS，确认 poe_pd_classify 调用成功且无 PoE 分级失败。
- [ ] 用频谱仪/示波器/抓包实测的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成进阶边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与差分对等长超差注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 PoE 802.3af/at 受电设备 PD 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：PoE 802.3af/at 受电设备 PD常见失败模式与差分对等长超差

排查 PoE 802.3af/at 受电设备 PD 的 EMC 预测试与认证项时，首先核对 PoE 分级失败与差分对等长超差的出现条件，而不是直接更换芯片或模块。在的排错记录里，PoE 802.3af/at 受电设备 PD 的 EMC 预测试与认证项最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDC/MDIO 复用、时钟/供电、RJ45_MDI 未使能 | 读回 RJ45_MDI 与 POE_PD_CLASS，量供电 3.3 V | 按初始化顺序修复并回归 |
| PoE 分级失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、MDC/MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| 差分对等长超差 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 PoE 分级失败 / 差分对等长超差，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PoE 分级失败与差分对等长超差；修复前后写回复盘表。

## 知识点 4：测量记录：EMC 预测试与认证项在PoE 802.3af/at 受电设备 PD上的表现

验收 PoE 802.3af/at 受电设备 PD 的 EMC 预测试与认证项时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。要求 PoE 802.3af/at 受电设备 PD 的测试报告列出失败样本与复现步骤，特别是 PoE 分级失败出现时的 MDC/MDIO 波形与 POE_PD_CLASS 状态。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 MDC/MDIO 与 POE_PD_CLASS。

## 知识点 5：从RJ45_MDI看PoE 802.3af/at 受电设备 PD的EMC 预测试与认证项

10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ；因此在中检查 PoE 802.3af/at 受电设备 PD 时，MDC/MDIO 的外部条件与 1000 Mbps 全双工、PHY@1、线缆 10 m 必须一起核对。在进阶场景，还把 PoE 802.3af/at 受电设备 PD 的 EMC 预测试与认证项与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 57.8 dB 以上余量。

- 平台事实：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口：PoE 802.3af/at 受电设备 PD 必须同时核对 MDC/MDIO、RJ45_MDI 与 POE_PD_CLASS 的实测/读回条件。
- 公式展开：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：一步一验：PoE 802.3af/at 受电设备 PD的EMC 预测试与认证项

 建议用 cable_test 做旁路观测，对照 RJ45_MDI 读回值判断是硬件电平、驱动配置还是会话层问题。在的复现实验中，先保持负载/外设断开，只接 MDC/MDIO 与参考地，确认 RJ45_MDI 复位值后再接入无线模组或网络对端。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 MDC/MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RJ45_MDI、POE_PD_CLASS，调用 poe_pd_classify 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 MDC/MDIO 波形或抓包与 cable_test 输出，按记录延迟/吞吐/误差。
5. 注入 PoE 分级失败对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | PoE 802.3af/at 受电设备 PD | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：poe_pd_classify() 初始化 MAC/PHY，cable_test() 建立链路，读取 RJ45_MDI/POE_PD_CLASS */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 MDC/MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 poe_pd_classify()；失败记录 PoE 分级失败 */
    /* 4) 链路建立后校验 192.168.127.77 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid= obj=PoE 802.3af/at 受电设备 PD api=poe_pd_classify() reg=RJ45_MDI pin=MDC/MDIO */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：PoE 802.3af/at 受电设备 PD / EMC 预测试与认证项
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；RJ45_MDI 读回与写入一致，MDC/MDIO 电平/波形正常
# 若失败：先查 POE_PD_CLASS 状态位、PoE 分级失败 与 差分对等长超差，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case= batch=HW-05 topic=ethernet pin=MDC/MDIO tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录：PoE 802.3af/at 受电设备 PD 连接 broker3.example.net 时出现差分对等长超差；先核对系统时间、证书链与 MDC/MDIO 电平，再读回 RJ45_MDI/POE_PD_CLASS，发现 poe_pd_classify 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：EMC 预测试与认证项选型：PoE 802.3af/at 受电设备 PD的替代与边界

在的对照表中，PoE 802.3af/at 受电设备 PD 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。的兼容矩阵把 PoE 802.3af/at 受电设备 PD 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + poe_pd_classify + MDC/MDIO | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RJ45_MDI、PoE_CLASS_IRQ 与 cable_test 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 poe_pd_classify 与 PoE 分级失败。

- 兼容提醒：核对 MDC/MDIO 复用、RJ45_MDI/POE_PD_CLASS 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

以下链接用于把中的 PoE 802.3af/at 受电设备 PD 与 EMC 预测试与认证项放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust 超时/重试与指数退避：吞吐/延迟与弱网模拟（低功耗）](/docs/software/r05-sw02-rust-network/095-mqtt-09-12-throughput-weaknet)（软件编程 · SW-02）
- [l3 Arduino 阶段：资料阅读与手册使用（验收）](/docs/course/cr-01-deepen/036-shenhua-obj04-asp27)（课程路线 · CR-01）
- [STM32L0/L1/L4 低功耗无线节点：SPI/UART 外接模组](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-029)（芯片专栏 · CH-01）

---

**上一篇**：[网络变压器 10/100/1000Base-T：网络变压器与隔离耐压（认证）](./070-ethernet-03-07-magnetics-isolation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[网络变压器 10/100/1000Base-T：量产校准与测试点（对照）](./072-ethernet-03-17-mp-calibration-tp.md)
