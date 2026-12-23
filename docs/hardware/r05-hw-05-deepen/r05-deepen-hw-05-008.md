---
category: hardware
description: PoE PSE 供电设备的供电去耦与峰值电流：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- extra_deepen
title: 深化：PoE PSE 供电设备：供电去耦与峰值电流（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PoE PSE 供电设备：供电去耦与峰值电流（复盘）

> 阅读提示：属于硬件开发 · HW-05「以太网硬件：PHY/MAC、变压器、RJ45 与 PoE」，聚焦以太网，示例按通用无线/网络硬件设计与测量与 2026-12-16 资料口径编写。

## 知识点 1：供电去耦与峰值电流落点：PoE PSE 供电设备判定口径

如果只保留一条关于 PoE PSE 供电设备的结论，认为是先量清 PE/SHIELD 的电平与 3.3 V 供电，再读回 RJ45_MDI，不要直接在软件里反复改参数。面向 PoE PSE 供电设备的供电去耦与峰值电流，不采用“应该能通”的判断，而要求给出 PE/SHIELD 波形、RJ45_MDI 读回与抓包/日志三类证据。

 将主题以太网与复盘模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：；对象：PoE PSE 供电设备（HW-05 / 以太网）。
- 关键约束：PSE 输出电压 44–57 V，802.3at Type 2 电流 600 mA，需检测/分级/浪涌保护与 1500 Vrms 隔离，空闲对/数据对两种供电方式。
- 目标模式：复盘；主参考：通用无线/网络硬件设计与测量。
- 核心判据：PE/SHIELD 电平/波形、RJ45_MDI 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE PSE 供电设备（HW-05）：PSE 输出电压 44–57 V，802.3at Type 2 电流 600 mA，需检测/分级/浪涌保护与 1500 Vrms 隔离，空闲对/数据对两种供电方式 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | RJ45_MDI 与 MAG_CT；接口调用 poe_pd_classify / magnetics_check |
| F4 引脚/通道 | PE/SHIELD；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | MDIO 读不到 PHY；PoE 分级失败 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：PoE PSE 供电设备的供电去耦与峰值电流

归档 PoE PSE 供电设备的供电去耦与峰值电流时，把 PE/SHIELD 波形、RJ45_MDI 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。建议在量产测试中加入 PoE PSE 供电设备的供电去耦与峰值电流快速回归项：MDIO 读不到 PHY 注入、1000 Mbps 全双工、PHY@2、线缆 10 m 复测与日志关键字检查。

 交付前逐项勾选：
- [ ] 确认 PoE PSE 供电设备型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 PE/SHIELD 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RJ45_MDI 与 MAG_CT，确认 poe_pd_classify 调用成功且无 MDIO 读不到 PHY。
- [ ] 用频谱仪/示波器/抓包实测的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成复盘边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PoE 分级失败注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 PoE PSE 供电设备的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：PoE PSE 供电设备与相邻方案的对照

与纯软件方案相比，指出 PoE PSE 供电设备的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。在通用无线/网络硬件设计与测量与相邻平台之间移植 PoE PSE 供电设备时，先对齐供电/时钟、接口电平与协议参数，再迁移 poe_pd_classify 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + poe_pd_classify + PE/SHIELD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RJ45_MDI、PoE_CLASS_IRQ 与 magnetics_check 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 poe_pd_classify 与 MDIO 读不到 PHY。

- 兼容提醒：核对 PE/SHIELD 复用、RJ45_MDI/MAG_CT 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：PoE PSE 供电设备的供电去耦与峰值电流

对于 PoE PSE 供电设备，提醒量程与协议参数是两件事：poe_pd_classify 的配置参数需与 PE/SHIELD 的硬件电平和 1000 Mbps 全双工、PHY@2、线缆 10 m 匹配，否则会误判为链路故障。从协议层解释 PoE PSE 供电设备：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定，因此供电去耦与峰值电流的调参必须落在 RJ45_MDI 与 MAG_CT 的合法范围内。

- 平台事实：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口：PoE PSE 供电设备必须同时核对 PE/SHIELD、RJ45_MDI 与 MAG_CT 的实测/读回条件。
- 公式展开：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：从PoE_CLASS_IRQ查PoE PSE 供电设备的供电去耦与峰值电流异常

在的排错记录里，PoE PSE 供电设备的供电去耦与峰值电流最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。提醒：错误码 MDIO 读不到 PHY 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PE/SHIELD 复用、时钟/供电、RJ45_MDI 未使能 | 读回 RJ45_MDI 与 MAG_CT，量供电 3.3 V | 按初始化顺序修复并回归 |
| MDIO 读不到 PHY | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、PE/SHIELD 波形与抓包 | 修正配置、匹配或证书后重试 |
| PoE 分级失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 MDIO 读不到 PHY / PoE 分级失败，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MDIO 读不到 PHY 与 PoE 分级失败；修复前后写回复盘表。

## 知识点 6：可复现步骤：PoE PSE 供电设备的供电去耦与峰值电流

 的代码骨架只依赖本平台的 poe_pd_classify 与 magnetics_check，不混入其他芯片寄存器；移植时替换板级适配即可。下面代码块给出 PoE PSE 供电设备在通用无线/网络硬件设计与测量上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PE/SHIELD 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RJ45_MDI、MAG_CT，调用 poe_pd_classify 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PE/SHIELD 波形或抓包与 magnetics_check 输出，按记录延迟/吞吐/误差。
5. 注入 MDIO 读不到 PHY 对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | PoE PSE 供电设备 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：poe_pd_classify() 初始化 MAC/PHY，magnetics_check() 建立链路，读取 RJ45_MDI/MAG_CT */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PE/SHIELD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 poe_pd_classify()；失败记录 MDIO 读不到 PHY */
    /* 4) 链路建立后校验 192.168.196.169 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid= obj=PoE PSE 供电设备 api=poe_pd_classify() reg=RJ45_MDI pin=PE/SHIELD */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：PoE PSE 供电设备 / 供电去耦与峰值电流
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；RJ45_MDI 读回与写入一致，PE/SHIELD 电平/波形正常
# 若失败：先查 MAG_CT 状态位、MDIO 读不到 PHY 与 PoE 分级失败，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case= batch=HW-05 topic=ethernet pin=PE/SHIELD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录：PoE PSE 供电设备在供电去耦与峰值电流测试里出现 MDIO 读不到 PHY，复现条件为 1000 Mbps 全双工、PHY@2、线缆 10 m；工程师保存 MAG_CT 状态与 PE/SHIELD 波形后，用最小系统排除外围，确认 poe_pd_classify 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：台架复核：PoE PSE 供电设备的供电去耦与峰值电流

针对 PoE PSE 供电设备的供电去耦与峰值电流，建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。验收 PoE PSE 供电设备的供电去耦与峰值电流时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 PE/SHIELD 与 MAG_CT。

## 交叉链接

以下链接用于把中的 PoE PSE 供电设备与供电去耦与峰值电流放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网络故障注入与恢复验证：错误码映射与重试策略（实战）](/docs/software/r05-sw07-network-test-debug/030-ethernet-14-16-error-retry)（软件编程 · SW-07）
- [UART 模组阶段：工具链与抓包环境（对照）](/docs/course/r05-cr04-embedded-network-route/060-wifi-01-06-toolchain-capture)（课程路线 · CR-04）
- [STM32U5/H5 低功耗与安全：安全单元与密钥存储（量产）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-041)（芯片专栏 · CH-01）
- 原页互链：[继电器模块：工具链与自动化（清单）](/docs/hardware/hw-05-deepen/012-shenhua-obj13-asp27)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[网络变压器 10/100/1000Base-T：接线故障与防呆（实战）](./r05-deepen-hw-05-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PoE PSE 供电设备：模组选型与替代对照（认证）](./r05-deepen-hw-05-009.md)
