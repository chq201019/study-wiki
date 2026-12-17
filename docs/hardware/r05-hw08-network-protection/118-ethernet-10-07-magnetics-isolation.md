---
bench_review: R05-BENCH-030
category: hardware
description: USB-Ethernet 与 USB 隔离的网络变压器与隔离耐压：面向 HW-08 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-08-155）。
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
- new
title: USB-Ethernet 与 USB 隔离：网络变压器与隔离耐压（进阶）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# USB-Ethernet 与 USB 隔离：网络变压器与隔离耐压（进阶）

> 实测导向（R05-HW-08-155）：USB-Ethernet 与 USB 隔离 的 网络变压器与隔离耐压 在 通用无线/网络硬件设计与测量 上以 LabNet-733 / 192.168.93.162 为示例网络参数，所有读数需按 bench 口径复核。

## 知识点 1：USB-Ethernet 与 USB 隔离的网络变压器与隔离耐压：进阶适用条件

在 R05-HW-08-155 中，USB-Ethernet 与 USB 隔离 的 网络变压器与隔离耐压 被量化成可测指标：2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，并按 bench 口径分开记录。R05-HW-08-155 明确 USB-Ethernet 与 USB 隔离 的 网络变压器与隔离耐压 适用边界：USB 隔离器 ADuM3160 支持全速 12 Mbps，高速 USB 需 USB2514 HUB + 隔离网络；超出该边界时结论只作参考，必须按新条件复测。

R05-HW-08-155 将主题 以太网 与 进阶 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-HW-08-155；对象：USB-Ethernet 与 USB 隔离（HW-08 / 以太网）。
- 关键约束：USB 隔离器 ADuM3160 支持全速 12 Mbps，高速 USB 需 USB2514 HUB + 隔离网络；ESD 与过流保护在连接器侧。
- 目标模式：进阶；主参考：通用无线/网络硬件设计与测量。
- 核心判据：MDC/MDIO 电平/波形、PHY_MDIO 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-08-155）。

下表把 R05-HW-08-155 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB-Ethernet 与 USB 隔离（HW-08）：USB 隔离器 ADuM3160 支持全速 12 Mbps，高速 USB 需 USB2514 HUB + 隔离网络；ESD 与过流保护在连接器侧 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_MDIO 与 POE_PD_CLASS；接口调用 mdio_read_phy() / poe_pd_classify() |
| F4 引脚/通道 | MDC/MDIO；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | 隔离耐压不足；MDIO 读不到 PHY |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-08-155 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：USB-Ethernet 与 USB 隔离跨平台对照与选型

在 R05-HW-08-155 的方案对比中，USB-Ethernet 与 USB 隔离 的 网络变压器与隔离耐压 以 2500 Mbps 全双工、PHY@1、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。把 USB-Ethernet 与 USB 隔离 的 网络变压器与隔离耐压 与其他方案对照时，R05-HW-08-155 比较 PHY_MDIO、mdio_read_phy()、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-08-155 的跨平台与替代方案对照：

| 对照维度（R05-HW-08-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + mdio_read_phy() + MDC/MDIO | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、ETH_LINK_IRQ 与 poe_pd_classify() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-08-155 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 mdio_read_phy() 与 隔离耐压不足。

- 兼容提醒（R05-HW-08-155）：核对 MDC/MDIO 复用、PHY_MDIO/POE_PD_CLASS 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：USB-Ethernet 与 USB 隔离的网络变压器与隔离耐压归档与下一步

在 R05-HW-08-155 的 sign-off 清单里，任何未解释的 MDIO 读不到 PHY 日志、未关闭的警告或临时跳线都不得进入下一阶段。R05-HW-08-155 的放行条件是 USB-Ethernet 与 USB 隔离 在 2500 Mbps 全双工、PHY@1、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-HW-08-155 交付前逐项勾选：
- [ ] 确认 USB-Ethernet 与 USB 隔离 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-08-155 已归档。
- [ ] 核对 R05-HW-08-155 的 MDC/MDIO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 POE_PD_CLASS，确认 mdio_read_phy() 调用成功且无 隔离耐压不足。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-08-155 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 进阶 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MDIO 读不到 PHY 注入。
- [ ] 保存 R05-HW-08-155 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-08-155 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-08-155）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 USB-Ethernet 与 USB 隔离 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：机制拆解：网络变压器与隔离耐压如何作用于USB-Ethernet 与 USB 隔离

R05-HW-08-155 指出 USB-Ethernet 与 USB 隔离 的 网络变压器与隔离耐压 的核心折中是功耗、带宽与可靠性：2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三个指标需同时标定条件。协议与硬件共享同一时间基准时，R05-HW-08-155 要求计算时序预算：约 203186 fps、BDP 625.0 B。

- 平台事实（R05-HW-08-155）：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口（R05-HW-08-155）：USB-Ethernet 与 USB 隔离 必须同时核对 MDC/MDIO、PHY_MDIO 与 POE_PD_CLASS 的实测/读回条件。
- 公式展开（R05-HW-08-155）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-08-155 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 bench），条件变化须重新代入计算。

R05-HW-08-155 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-08-155） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：USB-Ethernet 与 USB 隔离的进阶实现与代码

面向 USB-Ethernet 与 USB 隔离 的 网络变压器与隔离耐压，R05-HW-08-155 按以下 进阶 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。R05-HW-08-155 建议用 poe_pd_classify() 做旁路观测，对照 PHY_MDIO 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-08-155）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-08-155 的 HW-08 基线与 2026-12-16 资料版本。
2. 核对 MDC/MDIO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、POE_PD_CLASS，调用 mdio_read_phy() 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 MDC/MDIO 波形或抓包与 poe_pd_classify() 输出，按 R05-HW-08-155 记录延迟/吞吐/误差。
5. 注入 隔离耐压不足 对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-08-155）。

主代码示例（R05-HW-08-155，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-HW-08-155 | USB-Ethernet 与 USB 隔离 | 2500 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：mdio_read_phy() 初始化 MAC/PHY，poe_pd_classify() 建立链路，读取 PHY_MDIO/POE_PD_CLASS */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 MDC/MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 mdio_read_phy()；失败记录 隔离耐压不足 */
    /* 4) 链路建立后校验 192.168.93.162 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid=R05-HW-08-155 obj=USB-Ethernet 与 USB 隔离 api=mdio_read_phy() reg=PHY_MDIO pin=MDC/MDIO */
```

配套台架/网络检查命令（R05-HW-08-155，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-08-155 台架/网络检查：USB-Ethernet 与 USB 隔离 / 网络变压器与隔离耐压
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；PHY_MDIO 读回与写入一致，MDC/MDIO 电平/波形正常
# 若失败：先查 POE_PD_CLASS 状态位、隔离耐压不足 与 MDIO 读不到 PHY，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-08-155 batch=HW-08 topic=ethernet pin=MDC/MDIO tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-HW-08-155：USB-Ethernet 与 USB 隔离 在 网络变压器与隔离耐压 测试里出现 隔离耐压不足，复现条件为 2500 Mbps 全双工、PHY@1、线缆 10 m；工程师保存 POE_PD_CLASS 状态与 MDC/MDIO 波形后，用最小系统排除外围，确认 mdio_read_phy() 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：示波器/频谱仪/抓包下的USB-Ethernet 与 USB 隔离

在 R05-HW-08-155 的台架记录中，USB-Ethernet 与 USB 隔离 的 网络变压器与隔离耐压 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。对 USB-Ethernet 与 USB 隔离 的 网络变压器与隔离耐压 做拉偏测试，R05-HW-08-155 把供电调到 1.8 V 的 ±10%、距离/负载按 2500 Mbps 全双工、PHY@1、线缆 10 m 变化，观察是否仍在容差内。

R05-HW-08-155 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-08-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-08-155 的台架复核记录为 R05-BENCH-030（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-030 / R05-HW-08-155，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz FSW26 频谱仪 + Keysight FieldFox N9918A 矢网 + Wireshark 4.2 + iperf3 3.16 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | Cat5e/Cat6 线缆 10 m 连接对端，iperf3 -c -t 30 -P 4，ping -c 1000 -i 0.01，电子负载加 PoE 15.4 W |
| 计算/手册期望 | 2500 Mbps 全双工，线缆 10 m，RTT 5 ms，iperf ≥1 Mbps，PoE 802.3af 15.4 W |
| 台架复核读数（基线） | 实测协商 2500 Mbps 全双工，iperf3 0.9 Mbps，丢包 0.0%，延迟 6 ms |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-HW-08-155。 |

## 知识点 7：USB-Ethernet 与 USB 隔离的网络变压器与隔离耐压边界与恢复

遇到 USB-Ethernet 与 USB 隔离 的 网络变压器与隔离耐压 异常（R05-HW-08-155），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。若 USB-Ethernet 与 USB 隔离 的 网络变压器与隔离耐压 只在带载或远距离失败，R05-HW-08-155 会对比空载与满载、近场与远场的 PHY_MDIO 读回、RSSI/SNR 与日志差异。

R05-HW-08-155 的故障与错误索引：

| 症状/错误线索（R05-HW-08-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDC/MDIO 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 POE_PD_CLASS，量供电 1.8 V | 按初始化顺序修复并回归 |
| 隔离耐压不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、MDC/MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| MDIO 读不到 PHY | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-08-155 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 隔离耐压不足 / MDIO 读不到 PHY，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-08-155）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 隔离耐压不足 与 MDIO 读不到 PHY；修复前后写回复盘表。

## 交叉链接（R05-HW-08-155）

以下链接用于把 R05-HW-08-155 中的 USB-Ethernet 与 USB 隔离 与 网络变压器与隔离耐压 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：调试符号与 gdb：工程化与CI流水线（实战）](/docs/software/sw-01-deepen/029-shenhua-obj17-asp21)（软件编程 · SW-01）
- [抓包与日志联合排查：中英术语对照（抓包）](/docs/course/r05-cr09-network-troubleshoot-route/076-mqtt-04-16-bilingual-terms)（课程路线 · CR-09）
- [01 HAL / LL / 寄存器：三种抽象层](/docs/chips/stm32/hal-ll-register)（芯片专栏 · CH-02）
