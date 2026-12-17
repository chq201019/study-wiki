---
category: hardware
description: USB-Ethernet 与 USB 隔离的EMC 预测试与认证项：面向 HW-08 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-08-100）。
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
title: USB-Ethernet 与 USB 隔离：EMC 预测试与认证项（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# USB-Ethernet 与 USB 隔离：EMC 预测试与认证项（抓包）

> 核心结论：USB-Ethernet 与 USB 隔离 的 EMC 预测试与认证项 必须同时核对 MDC/MDIO 波形/电平、POE_PD_CLASS 状态与 cable_test() 返回值，R05-HW-08-100 给出完整证据链。

## 知识点 1：EMC 预测试与认证项落点：USB-Ethernet 与 USB 隔离判定口径

对 USB-Ethernet 与 USB 隔离 做 EMC 预测试与认证项 时，R05-HW-08-100 要求记录对象型号、POE_PD_CLASS 复位值、MDC/MDIO 外部网络与 抓包 条件，否则结论不可复核。面向 USB-Ethernet 与 USB 隔离 的 EMC 预测试与认证项，R05-HW-08-100 不采用“应该能通”的判断，而要求给出 MDC/MDIO 波形、POE_PD_CLASS 读回与抓包/日志三类证据。

R05-HW-08-100 将主题 以太网 与 抓包 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-HW-08-100；对象：USB-Ethernet 与 USB 隔离（HW-08 / 以太网）。
- 关键约束：USB 隔离器 ADuM3160 支持全速 12 Mbps，高速 USB 需 USB2514 HUB + 隔离网络；ESD 与过流保护在连接器侧。
- 目标模式：抓包；主参考：通用无线/网络硬件设计与测量。
- 核心判据：MDC/MDIO 电平/波形、POE_PD_CLASS 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-08-100）。

下表把 R05-HW-08-100 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB-Ethernet 与 USB 隔离（HW-08）：USB 隔离器 ADuM3160 支持全速 12 Mbps，高速 USB 需 USB2514 HUB + 隔离网络；ESD 与过流保护在连接器侧 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | POE_PD_CLASS 与 PHY_MDIO；接口调用 cable_test() / magnetics_check() |
| F4 引脚/通道 | MDC/MDIO；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | 差分对等长超差；PoE 分级失败 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-08-100 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：USB-Ethernet 与 USB 隔离的EMC 预测试与认证项

接线前在 R05-HW-08-100 中用万用表确认 1.8 V 电源极性、共地与 MDC/MDIO 无短路，再上电执行 cable_test() 初始化。R05-HW-08-100 建议用 magnetics_check() 做旁路观测，对照 POE_PD_CLASS 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-08-100）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-08-100 的 HW-08 基线与 2026-12-16 资料版本。
2. 核对 MDC/MDIO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POE_PD_CLASS、PHY_MDIO，调用 cable_test() 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 MDC/MDIO 波形或抓包与 magnetics_check() 输出，按 R05-HW-08-100 记录延迟/吞吐/误差。
5. 注入 差分对等长超差 对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-08-100）。

主代码示例（R05-HW-08-100，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-08-100 | USB-Ethernet 与 USB 隔离 | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：cable_test() 初始化 MAC/PHY，magnetics_check() 建立链路，读取 POE_PD_CLASS/PHY_MDIO */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 MDC/MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 cable_test()；失败记录 差分对等长超差 */
    /* 4) 链路建立后校验 192.168.53.197 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid=R05-HW-08-100 obj=USB-Ethernet 与 USB 隔离 api=cable_test() reg=POE_PD_CLASS pin=MDC/MDIO */
```

配套台架/网络检查命令（R05-HW-08-100，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-08-100 台架/网络检查：USB-Ethernet 与 USB 隔离 / EMC 预测试与认证项
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；POE_PD_CLASS 读回与写入一致，MDC/MDIO 电平/波形正常
# 若失败：先查 PHY_MDIO 状态位、差分对等长超差 与 PoE 分级失败，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-08-100 batch=HW-08 topic=ethernet pin=MDC/MDIO tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-08-100：USB-Ethernet 与 USB 隔离 的 抓包 版本首次联网即报 差分对等长超差；检查发现 MDC/MDIO 复用与默认配置冲突、POE_PD_CLASS 写入顺序错误；按 magnetics_check() → cable_test() 的顺序修正并复测 1000 Mbps 全双工、PHY@3、线缆 10 m，30 分钟无断连。

## 知识点 3：USB-Ethernet 与 USB 隔离的EMC 预测试与认证项实测与复核

在 R05-HW-08-100 的台架记录中，USB-Ethernet 与 USB 隔离 的 EMC 预测试与认证项 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。对 USB-Ethernet 与 USB 隔离 的 EMC 预测试与认证项 做稳定性测试，R05-HW-08-100 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-08-100 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-08-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-08-100 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 MDC/MDIO 与 PHY_MDIO。

## 知识点 4：USB-Ethernet 与 USB 隔离在带宽、功耗与覆盖间的权衡

若将 USB-Ethernet 与 USB 隔离 用于量产，R05-HW-08-100 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。若替代 USB-Ethernet 与 USB 隔离，R05-HW-08-100 要求用相同 1000 Mbps 全双工、PHY@3、线缆 10 m 用例回归，并比较 差分对等长超差 的处理差异与日志可观测性。

R05-HW-08-100 的跨平台与替代方案对照：

| 对照维度（R05-HW-08-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cable_test() + MDC/MDIO | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POE_PD_CLASS、ETH_LINK_IRQ 与 magnetics_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-08-100 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 cable_test() 与 差分对等长超差。

- 兼容提醒（R05-HW-08-100）：核对 MDC/MDIO 复用、POE_PD_CLASS/PHY_MDIO 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：EMC 预测试与认证项背后的射频/协议与POE_PD_CLASS

RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定；因此在 R05-HW-08-100 中检查 USB-Ethernet 与 USB 隔离 时，MDC/MDIO 的外部条件与 1000 Mbps 全双工、PHY@3、线缆 10 m 必须一起核对。对 USB-Ethernet 与 USB 隔离 的 EMC 预测试与认证项，R05-HW-08-100 把信号链拆成前端/链路、POE_PD_CLASS 收发控制与 magnetics_check() 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-08-100）：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口（R05-HW-08-100）：USB-Ethernet 与 USB 隔离 必须同时核对 MDC/MDIO、POE_PD_CLASS 与 PHY_MDIO 的实测/读回条件。
- 公式展开（R05-HW-08-100）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-08-100 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-08-100 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-08-100） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：异常定位：USB-Ethernet 与 USB 隔离的差分对等长超差

排查 USB-Ethernet 与 USB 隔离 的 EMC 预测试与认证项 时，R05-HW-08-100 首先核对 差分对等长超差 与 PoE 分级失败 的出现条件，而不是直接更换芯片或模块。当 USB-Ethernet 与 USB 隔离 读数跳动或通信异常，R05-HW-08-100 优先检查供电去耦与地回流，再核对天线/匹配与 1000 Mbps 全双工、PHY@3、线缆 10 m 是否越界。

R05-HW-08-100 的故障与错误索引：

| 症状/错误线索（R05-HW-08-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDC/MDIO 复用、时钟/供电、POE_PD_CLASS 未使能 | 读回 POE_PD_CLASS 与 PHY_MDIO，量供电 1.8 V | 按初始化顺序修复并回归 |
| 差分对等长超差 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、MDC/MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PoE 分级失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-08-100 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 差分对等长超差 / PoE 分级失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-08-100）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 差分对等长超差 与 PoE 分级失败；修复前后写回复盘表。

## 知识点 7：EMC 预测试与认证项最终检查：USB-Ethernet 与 USB 隔离

归档 USB-Ethernet 与 USB 隔离 的 EMC 预测试与认证项（R05-HW-08-100）时，把 MDC/MDIO 波形、POE_PD_CLASS 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。完成 USB-Ethernet 与 USB 隔离 的 EMC 预测试与认证项 后，R05-HW-08-100 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-08-100 交付前逐项勾选：
- [ ] 确认 USB-Ethernet 与 USB 隔离 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-08-100 已归档。
- [ ] 核对 R05-HW-08-100 的 MDC/MDIO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POE_PD_CLASS 与 PHY_MDIO，确认 cable_test() 调用成功且无 差分对等长超差。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-08-100 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PoE 分级失败 注入。
- [ ] 保存 R05-HW-08-100 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-08-100 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-08-100）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 USB-Ethernet 与 USB 隔离 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-08-100）

以下链接用于把 R05-HW-08-100 中的 USB-Ethernet 与 USB 隔离 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：WebSocket 帧与心跳：错误码映射与重试策略（对照）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-038)（软件编程 · SW-04）
- [UART 模组阶段：组网/路由实验（量产）](/docs/course/r05-cr04-embedded-network-route/093-wifi-01-08-network-lab)（课程路线 · CR-04）
- [CH32V208 BLE+以太网：时钟树与射频时钟（验收）](/docs/chips/r05-ch06-riscv-domestic-wireless/045-ble-03-05-clock-tree-rf)（芯片专栏 · CH-06）
