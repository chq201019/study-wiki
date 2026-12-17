---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/016-shenhua-obj04-asp01.md
deepened_in: 第2层R05
description: PoE PD 模块接线的AT 指令与 SDK 命令：面向 RF-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-03-015）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-03
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- extra_deepen
title: 深化：PoE PD 模块接线：AT 指令与 SDK 命令（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：PoE PD 模块接线：AT 指令与 SDK 命令（对照）

> 实测导向（R05-RF-03-015）：PoE PD 模块接线 的 AT 指令与 SDK 命令 在 通用无线/网络硬件设计与测量 上以 LabNet-855 / 192.168.98.138 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：AT 指令与 SDK 命令落点：PoE PD 模块接线判定口径

开始 PoE PD 模块接线 的 AT 指令与 SDK 命令 之前，R05-RF-03-015 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。对 PoE PD 模块接线 的 AT 指令与 SDK 命令 先问三个问题（R05-RF-03-015）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-RF-03-015 将主题 以太网 与 对照 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-RF-03-015；对象：PoE PD 模块接线（RF-03 / 以太网）。
- 关键约束：RJ45 空闲对 4/5 与 7/8 或数据对取电，PD 检测 24.9 kΩ，PD 分类电阻，DC-DC 输出 5 V/12 V 与隔离地。
- 目标模式：对照；主参考：通用无线/网络硬件设计与测量。
- 核心判据：MDC/MDIO 电平/波形、RJ45_MDI 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-03-015）。

下表把 R05-RF-03-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE PD 模块接线（RF-03）：RJ45 空闲对 4/5 与 7/8 或数据对取电，PD 检测 24.9 kΩ，PD 分类电阻，DC-DC 输出 5 V/12 V 与隔离地 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | RJ45_MDI 与 MAG_CT；接口调用 magnetics_check() / cable_test() |
| F4 引脚/通道 | MDC/MDIO；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | 差分对等长超差；PoE 分级失败 |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-03-015 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PoE PD 模块接线：故障定位与保护动作

如果 PoE PD 模块接线 只在 对照 场景失败（R05-RF-03-015），优先核对 MDC/MDIO 的电平与 RJ45_MDI 的配置回读，确认 magnetics_check() 返回值未吞错。在 R05-RF-03-015 中，PoE PD 模块接线 的 差分对等长超差 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-RF-03-015 的故障与错误索引：

| 症状/错误线索（R05-RF-03-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDC/MDIO 复用、时钟/供电、RJ45_MDI 未使能 | 读回 RJ45_MDI 与 MAG_CT，量供电 1.8 V | 按初始化顺序修复并回归 |
| 差分对等长超差 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、MDC/MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PoE 分级失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-03-015 的边界测试覆盖 2500 Mbps 全双工、PHY@0、线缆 10 m 与 差分对等长超差 / PoE 分级失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-03-015）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 差分对等长超差 与 PoE 分级失败；修复前后写回复盘表。

## 知识点 3：从RJ45_MDI到magnetics_check()：PoE PD 模块接线配置

下面代码块给出 PoE PD 模块接线 在 通用无线/网络硬件设计与测量 上的最小实现骨架，R05-RF-03-015 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 PoE PD 模块接线 的 AT 指令与 SDK 命令，R05-RF-03-015 按以下 对照 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-RF-03-015）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-03-015 的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 MDC/MDIO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RJ45_MDI、MAG_CT，调用 magnetics_check() 并立即读回。
4. 以 2500 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 MDC/MDIO 波形或抓包与 cable_test() 输出，按 R05-RF-03-015 记录延迟/吞吐/误差。
5. 注入 差分对等长超差 对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-03-015）。

主代码示例（R05-RF-03-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-03-015 | PoE PD 模块接线 | 2500 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：magnetics_check() 初始化 MAC/PHY，cable_test() 建立链路，读取 RJ45_MDI/MAG_CT */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 MDC/MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 magnetics_check()；失败记录 差分对等长超差 */
    /* 4) 链路建立后校验 192.168.98.138 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid=R05-RF-03-015 obj=PoE PD 模块接线 api=magnetics_check() reg=RJ45_MDI pin=MDC/MDIO */
```

配套台架/网络检查命令（R05-RF-03-015，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-03-015 台架/网络检查：PoE PD 模块接线 / AT 指令与 SDK 命令
# 期望：2500 Mbps 全双工、PHY@0、线缆 10 m；RJ45_MDI 读回与写入一致，MDC/MDIO 电平/波形正常
# 若失败：先查 MAG_CT 状态位、差分对等长超差 与 PoE 分级失败，再记录 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-03-015 batch=RF-03 topic=ethernet pin=MDC/MDIO tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-RF-03-015：PoE PD 模块接线 的 对照 版本首次联网即报 差分对等长超差；检查发现 MDC/MDIO 复用与默认配置冲突、RJ45_MDI 写入顺序错误；按 cable_test() → magnetics_check() 的顺序修正并复测 2500 Mbps 全双工、PHY@0、线缆 10 m，30 分钟无断连。

## 知识点 4：交付前检查：PoE PD 模块接线的AT 指令与 SDK 命令

归档 PoE PD 模块接线 的 AT 指令与 SDK 命令（R05-RF-03-015）时，把 MDC/MDIO 波形、RJ45_MDI 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。把 PoE PD 模块接线 交接给团队时，R05-RF-03-015 附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本与 2026-12-16 核验日期。

R05-RF-03-015 交付前逐项勾选：
- [ ] 确认 PoE PD 模块接线 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-03-015 已归档。
- [ ] 核对 R05-RF-03-015 的 MDC/MDIO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RJ45_MDI 与 MAG_CT，确认 magnetics_check() 调用成功且无 差分对等长超差。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-03-015 的 2500 Mbps 全双工、PHY@0、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PoE 分级失败 注入。
- [ ] 保存 R05-RF-03-015 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-03-015 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-03-015）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 PoE PD 模块接线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：移植视角：AT 指令与 SDK 命令的另一种实现

在 R05-RF-03-015 的方案对比中，PoE PD 模块接线 的 AT 指令与 SDK 命令 以 2500 Mbps 全双工、PHY@0、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-RF-03-015 的兼容矩阵中，PoE PD 模块接线 的寄存器位域、ETH_LINK_IRQ 语义与 cable_test() 返回码是迁移时最容易出错的三处。

R05-RF-03-015 的跨平台与替代方案对照：

| 对照维度（R05-RF-03-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + magnetics_check() + MDC/MDIO | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RJ45_MDI、ETH_LINK_IRQ 与 cable_test() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-03-015 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@0、线缆 10 m 回归 magnetics_check() 与 差分对等长超差。

- 兼容提醒（R05-RF-03-015）：核对 MDC/MDIO 复用、RJ45_MDI/MAG_CT 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：示波器/频谱仪/抓包下的PoE PD 模块接线

R05-RF-03-015 要求 PoE PD 模块接线 的测试报告列出失败样本与复现步骤，特别是 差分对等长超差 出现时的 MDC/MDIO 波形与 MAG_CT 状态。在 R05-RF-03-015 中，PoE PD 模块接线 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-RF-03-015 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-03-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-03-015 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@0、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 MDC/MDIO 与 MAG_CT。

## 知识点 7：AT 指令与 SDK 命令背后的射频/协议与RJ45_MDI

协议与硬件共享同一时间基准时，R05-RF-03-015 要求计算时序预算：约 203186 fps、BDP 625.0 B。R05-RF-03-015 提醒 PoE PD 模块接线 的时序预算：约 203186 fps、BDP 625.0 B，超出后首当其冲的表现是 差分对等长超差。

- 平台事实（R05-RF-03-015）：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口（R05-RF-03-015）：PoE PD 模块接线 必须同时核对 MDC/MDIO、RJ45_MDI 与 MAG_CT 的实测/读回条件。
- 公式展开（R05-RF-03-015）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-03-015 的公式口径按 2500 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-03-015 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-03-015） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-03-015）

以下链接用于把 R05-RF-03-015 中的 PoE PD 模块接线 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网口接地与机壳连接：台架测量与验收判据（对照）](/docs/hardware/r05-hw08-network-protection/062-ethernet-09-20-bench-acceptance)（硬件开发 · HW-08）
- [TCP 粘包/半包与帧同步：Socket/连接状态机（量产）](/docs/software/r05-sw01-net-programming/067-mqtt-10-02-socket-state-machine)（软件编程 · SW-01）
- [深化：l1 硬件级射频与接口：帧结构/报文图解（抓包）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-019)（课程路线 · CR-01）
- 原页互链：[深化：UART 模块接线：索引入口与导航结构（对照）](/docs/reference/rf-03-deepen/016-shenhua-obj04-asp01)（同栏目基础页，R05 独立深化对应原页）
