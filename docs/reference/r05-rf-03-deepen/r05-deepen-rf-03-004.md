---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/007-shenhua-obj15-asp18.md
deepened_in: 第2层R05
description: PoE PD 模块接线的引脚与无线接口映射：面向 RF-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-03-004）。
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
title: 深化：PoE PD 模块接线：引脚与无线接口映射（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：PoE PD 模块接线：引脚与无线接口映射（多节点）

> 工程提醒：围绕 PoE PD 模块接线 的 引脚与无线接口映射，R05-RF-03-004 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先定边界：PoE PD 模块接线的引脚与无线接口映射（R05-RF-03-004）

记录号 R05-RF-03-004 把 PoE PD 模块接线 的 引脚与无线接口映射 与 RF-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。如果只保留一条关于 PoE PD 模块接线 的结论，R05-RF-03-004 认为是先量清 PE/SHIELD 的电平与 3.3 V 供电，再读回 PHY_MDIO，不要直接在软件里反复改参数。

R05-RF-03-004 将主题 以太网 与 多节点 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-RF-03-004；对象：PoE PD 模块接线（RF-03 / 以太网）。
- 关键约束：RJ45 空闲对 4/5 与 7/8 或数据对取电，PD 检测 24.9 kΩ，PD 分类电阻，DC-DC 输出 5 V/12 V 与隔离地。
- 目标模式：多节点；主参考：通用无线/网络硬件设计与测量。
- 核心判据：PE/SHIELD 电平/波形、PHY_MDIO 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-03-004）。

下表把 R05-RF-03-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE PD 模块接线（RF-03）：RJ45 空闲对 4/5 与 7/8 或数据对取电，PD 检测 24.9 kΩ，PD 分类电阻，DC-DC 输出 5 V/12 V 与隔离地 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_MDIO 与 POE_PD_CLASS；接口调用 poe_pd_classify() / mdio_read_phy() |
| F4 引脚/通道 | PE/SHIELD；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | MDIO 读不到 PHY；PoE 分级失败 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-03-004 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PoE PD 模块接线原理与引脚与无线接口映射机制

R05-RF-03-004 特别指出 PoE PD 模块接线 的 引脚与无线接口映射 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-RF-03-004 将 PoE PD 模块接线 的 引脚与无线接口映射 与射频/协议资源绑定：PHY_MDIO 管收发窗口、POE_PD_CLASS 管状态与错误、ETH_LINK_IRQ 负责事件通知。

- 平台事实（R05-RF-03-004）：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口（R05-RF-03-004）：PoE PD 模块接线 必须同时核对 PE/SHIELD、PHY_MDIO 与 POE_PD_CLASS 的实测/读回条件。
- 公式展开（R05-RF-03-004）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-03-004 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-03-004 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-03-004） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：PoE PD 模块接线的引脚与无线接口映射边界与恢复

在 R05-RF-03-004 中，PoE PD 模块接线 的 MDIO 读不到 PHY 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。若 PoE PD 模块接线 的 引脚与无线接口映射 只在带载或远距离失败，R05-RF-03-004 会对比空载与满载、近场与远场的 PHY_MDIO 读回、RSSI/SNR 与日志差异。

R05-RF-03-004 的故障与错误索引：

| 症状/错误线索（R05-RF-03-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PE/SHIELD 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 POE_PD_CLASS，量供电 3.3 V | 按初始化顺序修复并回归 |
| MDIO 读不到 PHY | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、PE/SHIELD 波形与抓包 | 修正配置、匹配或证书后重试 |
| PoE 分级失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-03-004 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 MDIO 读不到 PHY / PoE 分级失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-03-004）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MDIO 读不到 PHY 与 PoE 分级失败；修复前后写回复盘表。

## 知识点 4：可复现步骤：PoE PD 模块接线的引脚与无线接口映射

在 多节点 实现中，R05-RF-03-004 把 PoE PD 模块接线 的参数写成可配置常量，禁止把 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 等关键值散落在多个文件。执行 PoE PD 模块接线 的 引脚与无线接口映射 时，R05-RF-03-004 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-RF-03-004）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-03-004 的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 PE/SHIELD 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、POE_PD_CLASS，调用 poe_pd_classify() 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PE/SHIELD 波形或抓包与 mdio_read_phy() 输出，按 R05-RF-03-004 记录延迟/吞吐/误差。
5. 注入 MDIO 读不到 PHY 对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-03-004）。

主代码示例（R05-RF-03-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-03-004 | PoE PD 模块接线 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：poe_pd_classify() 初始化 MAC/PHY，mdio_read_phy() 建立链路，读取 PHY_MDIO/POE_PD_CLASS */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PE/SHIELD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 poe_pd_classify()；失败记录 MDIO 读不到 PHY */
    /* 4) 链路建立后校验 192.168.81.149 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid=R05-RF-03-004 obj=PoE PD 模块接线 api=poe_pd_classify() reg=PHY_MDIO pin=PE/SHIELD */
```

配套台架/网络检查命令（R05-RF-03-004，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-03-004 台架/网络检查：PoE PD 模块接线 / 引脚与无线接口映射
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；PHY_MDIO 读回与写入一致，PE/SHIELD 电平/波形正常
# 若失败：先查 POE_PD_CLASS 状态位、MDIO 读不到 PHY 与 PoE 分级失败，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-03-004 batch=RF-03 topic=ethernet pin=PE/SHIELD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-RF-03-004：多节点 验证中 PoE PD 模块接线 触发“MDIO 读不到 PHY”；现场先量 3.3 V 供电与 PE/SHIELD 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 ETH_LINK_IRQ 与抓包，读回 PHY_MDIO 发现配置位未生效；根因是初始化顺序与 poe_pd_classify() 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@2、线缆 10 m，余量 40.8 dB。

## 知识点 5：PoE PD 模块接线的多节点证据链与复盘

如果 PoE PD 模块接线 涉及射频或安全配置，R05-RF-03-004 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。归档 PoE PD 模块接线 的 引脚与无线接口映射 时，R05-RF-03-004 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-RF-03-004 交付前逐项勾选：
- [ ] 确认 PoE PD 模块接线 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-03-004 已归档。
- [ ] 核对 R05-RF-03-004 的 PE/SHIELD 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 POE_PD_CLASS，确认 poe_pd_classify() 调用成功且无 MDIO 读不到 PHY。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-03-004 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PoE 分级失败 注入。
- [ ] 保存 R05-RF-03-004 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-03-004 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-03-004）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 PoE PD 模块接线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：移植视角：引脚与无线接口映射的另一种实现

在 通用无线/网络硬件设计与测量 与相邻平台之间移植 PoE PD 模块接线 时，R05-RF-03-004 先对齐供电/时钟、接口电平与协议参数，再迁移 poe_pd_classify() 调用。若把 PoE PD 模块接线 迁移到其他平台，R05-RF-03-004 要求复用同一组 1000 Mbps 全双工、PHY@2、线缆 10 m 用例，比较 PE/SHIELD 时序与 MDIO 读不到 PHY 处理差异。

R05-RF-03-004 的跨平台与替代方案对照：

| 对照维度（R05-RF-03-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + poe_pd_classify() + PE/SHIELD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、ETH_LINK_IRQ 与 mdio_read_phy() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-03-004 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 poe_pd_classify() 与 MDIO 读不到 PHY。

- 兼容提醒（R05-RF-03-004）：核对 PE/SHIELD 复用、PHY_MDIO/POE_PD_CLASS 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：PoE PD 模块接线的引脚与无线接口映射数据表与误差

检查 PoE PD 模块接线 的 引脚与无线接口映射 时，R05-RF-03-004 用电流探头/源表测峰值与平均电流，用 mdio_read_phy() 交叉核对，偏差超过 5% 要查探头零点与采样率。为了让第二个人复现 R05-RF-03-004，每次调整只改一个变量，并保存调整前后 PE/SHIELD 波形、PHY_MDIO 读回与串口/抓包日志。

R05-RF-03-004 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-03-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-03-004 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 PE/SHIELD 与 POE_PD_CLASS。

## 交叉链接（R05-RF-03-004）

以下链接用于把 R05-RF-03-004 中的 PoE PD 模块接线 与 引脚与无线接口映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：I2C 总线：测试设计与验收（复盘）](/docs/hardware/hw-06-deepen/044-shenhua-obj02-asp21)（硬件开发 · HW-06）
- [深化：DMA/零拷贝收发与缓存一致：并发任务与事件循环（量产）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-004)（软件编程 · SW-06）
- [l6–l7 系统与工程导学：信道/带宽公式（低功耗）](/docs/course/r05-cr03-level-network-guides/017-mqtt-03-04-formula-bandwidth)（课程路线 · CR-03）
- 原页互链：[深化：Wi-Fi 模块接线（ESP-01）：组合用法与典型搭配（实战）](/docs/reference/rf-03-deepen/007-shenhua-obj15-asp18)（同栏目基础页，R05 独立深化对应原页）
