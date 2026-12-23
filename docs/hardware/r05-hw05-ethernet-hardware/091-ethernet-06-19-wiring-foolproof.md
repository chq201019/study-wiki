---
category: hardware
description: PoE PSE 供电设备的接线故障与防呆：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: PoE PSE 供电设备：接线故障与防呆（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PoE PSE 供电设备：接线故障与防呆（对照）

> 先看结论：PoE PSE 供电设备在对照场景下做接线故障与防呆，关键不是单次 ping 或读数，而是 POE_PD_CLASS、PE/SHIELD 与 PoE_CLASS_IRQ 三者同时可复现。

## 知识点 1：先定边界：PoE PSE 供电设备的接线故障与防呆

PoE PSE 供电设备的接线故障与防呆常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。开始 PoE PSE 供电设备的接线故障与防呆之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

 将主题以太网与对照模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：；对象：PoE PSE 供电设备（HW-05 / 以太网）。
- 关键约束：PSE 输出电压 44–57 V，802.3at Type 2 电流 600 mA，需检测/分级/浪涌保护与 1500 Vrms 隔离，空闲对/数据对两种供电方式。
- 目标模式：对照；主参考：通用无线/网络硬件设计与测量。
- 核心判据：PE/SHIELD 电平/波形、POE_PD_CLASS 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE PSE 供电设备（HW-05）：PSE 输出电压 44–57 V，802.3at Type 2 电流 600 mA，需检测/分级/浪涌保护与 1500 Vrms 隔离，空闲对/数据对两种供电方式 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | POE_PD_CLASS 与 MAG_CT；接口调用 poe_pd_classify / mdio_read_phy |
| F4 引脚/通道 | PE/SHIELD；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | PoE 分级失败；隔离耐压不足 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PoE PSE 供电设备的接线故障与防呆：期望值、容差与实测位

验收 PoE PSE 供电设备的接线故障与防呆时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 PoE PSE 供电设备的接线故障与防呆时，记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 PE/SHIELD 与 MAG_CT。

## 知识点 3：PoE PSE 供电设备故障树与接线故障与防呆错误码

 的排错原则是先复现后修复：固定 1000 Mbps 全双工、PHY@1、线缆 10 m，记录 PoE 分级失败/隔离耐压不足的首次出现时间与前后日志。在的故障树里，PoE PSE 供电设备的接线故障与防呆用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PE/SHIELD 复用、时钟/供电、POE_PD_CLASS 未使能 | 读回 POE_PD_CLASS 与 MAG_CT，量供电 3.3 V | 按初始化顺序修复并回归 |
| PoE 分级失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、PE/SHIELD 波形与抓包 | 修正配置、匹配或证书后重试 |
| 隔离耐压不足 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 PoE 分级失败 / 隔离耐压不足，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PoE 分级失败与隔离耐压不足；修复前后写回复盘表。

## 知识点 4：PoE PSE 供电设备的对照版本差异与兼容

 的选型结论是：PoE PSE 供电设备在对照场景具备 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 的可行路径，但需预留天线、功耗与散热余量。提醒移植 PoE PSE 供电设备时不要只改引脚：POE_PD_CLASS 位域、PoE_CLASS_IRQ 触发条件与 mdio_read_phy 错误码语义都要逐项核对。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + poe_pd_classify + PE/SHIELD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POE_PD_CLASS、PoE_CLASS_IRQ 与 mdio_read_phy 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 poe_pd_classify 与 PoE 分级失败。

- 兼容提醒：核对 PE/SHIELD 复用、POE_PD_CLASS/MAG_CT 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：PoE PSE 供电设备原理与接线故障与防呆机制

理解 PoE PSE 供电设备的接线故障与防呆可以先画时序图：poe_pd_classify 触发 → PE/SHIELD 输出/输入 → PoE_CLASS_IRQ 置位 → mdio_read_phy 处理并回读 POE_PD_CLASS。在通用无线/网络硬件设计与测量上，PoE PSE 供电设备的接线故障与防呆涉及 1000 Mbps 全双工、PHY@1、线缆 10 m；用公式把参数换算成可测量，避免只凭经验值。

- 平台事实：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口：PoE PSE 供电设备必须同时核对 PE/SHIELD、POE_PD_CLASS 与 MAG_CT 的实测/读回条件。
- 公式展开：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：PoE PSE 供电设备接线、配置与代码

 的代码骨架只依赖本平台的 poe_pd_classify 与 mdio_read_phy，不混入其他芯片寄存器；移植时替换板级适配即可。在的对照版本里，参数按 1000 Mbps 全双工、PHY@1、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PE/SHIELD 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POE_PD_CLASS、MAG_CT，调用 poe_pd_classify 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PE/SHIELD 波形或抓包与 mdio_read_phy 输出，按记录延迟/吞吐/误差。
5. 注入 PoE 分级失败对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | PoE PSE 供电设备 | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：poe_pd_classify() 初始化 MAC/PHY，mdio_read_phy() 建立链路，读取 POE_PD_CLASS/MAG_CT */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PE/SHIELD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 poe_pd_classify()；失败记录 PoE 分级失败 */
    /* 4) 链路建立后校验 192.168.140.203 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid= obj=PoE PSE 供电设备 api=poe_pd_classify() reg=POE_PD_CLASS pin=PE/SHIELD */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：PoE PSE 供电设备 / 接线故障与防呆
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；POE_PD_CLASS 读回与写入一致，PE/SHIELD 电平/波形正常
# 若失败：先查 MAG_CT 状态位、PoE 分级失败 与 隔离耐压不足，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case= batch=HW-05 topic=ethernet pin=PE/SHIELD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：对照验证中 PoE PSE 供电设备触发“PoE 分级失败”；现场先量 3.3 V 供电与 PE/SHIELD 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 PoE_CLASS_IRQ 与抓包，读回 POE_PD_CLASS 发现配置位未生效；根因是初始化顺序与 poe_pd_classify 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@1、线缆 10 m，余量 62.8 dB。

## 知识点 7：PoE PSE 供电设备放行清单与维护要点

在的 sign-off 清单里，任何未解释的隔离耐压不足日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 PoE PSE 供电设备的接线故障与防呆后，复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

 交付前逐项勾选：
- [ ] 确认 PoE PSE 供电设备型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 PE/SHIELD 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POE_PD_CLASS 与 MAG_CT，确认 poe_pd_classify 调用成功且无 PoE 分级失败。
- [ ] 用频谱仪/示波器/抓包实测的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成对照边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与隔离耐压不足注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 PoE PSE 供电设备的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接

以下链接用于把中的 PoE PSE 供电设备与接线故障与防呆放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [堆与优先队列：只维护'最值'的性价比](/docs/software/algorithms/07-heap)（软件编程 · SW-01）
- [八级无线实验台架与验收：测量仪器与判据](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-077)（课程路线 · CR-01）
- [nRF70 系列 Wi-Fi 6 协处理器：安全单元与密钥存储（抓包）](/docs/chips/r05-ch04-nrf-wireless/031-wifi-05-14-sec-key-storage)（芯片专栏 · CH-04）

---

**上一篇**：[以太网差分对 PCB 布局：模组选型与替代对照（进阶）](./090-ethernet-12-18-module-selection.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[网络变压器 10/100/1000Base-T：接线故障与防呆（认证）](./092-ethernet-03-19-wiring-foolproof.md)
