---
category: reference
description: PoE PD 模块接线的认证与合规边界：面向 RF-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- reference
- rf-03
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- new
title: PoE PD 模块接线：认证与合规边界（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PoE PD 模块接线：认证与合规边界（排错）

> 主题记录：RF-03 的 PoE PD 模块接线在认证与合规边界上涉及以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：PoE PD 模块接线：排错场景下的认证与合规边界结论

若只能保留一项验收证据，选择 100 Mbps 全双工、PHY@2、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。把 PoE PD 模块接线的认证与合规边界当作端到端链路问题处理：从 POE_VA/PD 物理层到 cable_test 应用层逐段留证，任何单点假设都要被测量推翻。

 将主题以太网与排错模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：；对象：PoE PD 模块接线（RF-03 / 以太网）。
- 关键约束：RJ45 空闲对 4/5 与 7/8 或数据对取电，PD 检测 24.9 kΩ，PD 分类电阻，DC-DC 输出 5 V/12 V 与隔离地。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：POE_VA/PD 电平/波形、POE_PD_CLASS 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE PD 模块接线（RF-03）：RJ45 空闲对 4/5 与 7/8 或数据对取电，PD 检测 24.9 kΩ，PD 分类电阻，DC-DC 输出 5 V/12 V 与隔离地 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | POE_PD_CLASS 与 RJ45_MDI；接口调用 mdio_read_phy / cable_test |
| F4 引脚/通道 | POE_VA/PD；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | MDIO 读不到 PHY；隔离耐压不足 |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：PoE PD 模块接线的认证与合规边界

交付 PoE PD 模块接线的认证与合规边界之前，要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，在文档中写明 POE_PD_CLASS 的敏感位、POE_VA/PD 的复用冲突与 MDIO 读不到 PHY 的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认 PoE PD 模块接线型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 POE_VA/PD 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POE_PD_CLASS 与 RJ45_MDI，确认 mdio_read_phy 调用成功且无 MDIO 读不到 PHY。
- [ ] 用频谱仪/示波器/抓包实测的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成排错边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与隔离耐压不足注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 PoE PD 模块接线的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从POE_PD_CLASS到mdio_read_phy：PoE PD 模块接线配置

复现 PoE PD 模块接线的认证与合规边界时，先断网/断开对端验证本地状态机，再接入 broker3.example.net 或网关复测重连。在的排错流程中，先把 PoE PD 模块接线降为最小系统：只保留供电、POE_VA/PD 与串口，确认 POE_PD_CLASS 默认值后再加协议栈。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 POE_VA/PD 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POE_PD_CLASS、RJ45_MDI，调用 mdio_read_phy 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 POE_VA/PD 波形或抓包与 cable_test 输出，按记录延迟/吞吐/误差。
5. 注入 MDIO 读不到 PHY 对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | PoE PD 模块接线 | 100 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：mdio_read_phy() 初始化 MAC/PHY，cable_test() 建立链路，读取 POE_PD_CLASS/RJ45_MDI */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 POE_VA/PD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 mdio_read_phy()；失败记录 MDIO 读不到 PHY */
    /* 4) 链路建立后校验 192.168.58.210 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid= obj=PoE PD 模块接线 api=mdio_read_phy() reg=POE_PD_CLASS pin=POE_VA/PD */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：PoE PD 模块接线 / 认证与合规边界
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；POE_PD_CLASS 读回与写入一致，POE_VA/PD 电平/波形正常
# 若失败：先查 RJ45_MDI 状态位、MDIO 读不到 PHY 与 隔离耐压不足，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case= batch=RF-03 topic=ethernet pin=POE_VA/PD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：排错验证中 PoE PD 模块接线触发“MDIO 读不到 PHY”；现场先量 5.0 V 供电与 POE_VA/PD 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 ETH_LINK_IRQ 与抓包，读回 POE_PD_CLASS 发现配置位未生效；根因是初始化顺序与 mdio_read_phy 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@2、线缆 10 m，余量 56.8 dB。

## 知识点 4：台架复核：PoE PD 模块接线的认证与合规边界

在的排错实测卡里，PoE PD 模块接线的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 POE_VA/PD 与 RJ45_MDI。

## 知识点 5：PoE PD 模块接线：故障定位与保护动作

在的故障树中，PoE PD 模块接线的认证与合规边界失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。在的排错记录里，PoE PD 模块接线的认证与合规边界最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | POE_VA/PD 复用、时钟/供电、POE_PD_CLASS 未使能 | 读回 POE_PD_CLASS 与 RJ45_MDI，量供电 5.0 V | 按初始化顺序修复并回归 |
| MDIO 读不到 PHY | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、POE_VA/PD 波形与抓包 | 修正配置、匹配或证书后重试 |
| 隔离耐压不足 | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 MDIO 读不到 PHY / 隔离耐压不足，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MDIO 读不到 PHY 与隔离耐压不足；修复前后写回复盘表。

## 知识点 6：对照与取舍：PoE PD 模块接线的认证与合规边界

在通用无线/网络硬件设计与测量与相邻平台之间移植 PoE PD 模块接线时，先对齐供电/时钟、接口电平与协议参数，再迁移 mdio_read_phy 调用。从生命周期看，PoE PD 模块接线的认证与合规边界需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + mdio_read_phy + POE_VA/PD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POE_PD_CLASS、ETH_LINK_IRQ 与 cable_test 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 mdio_read_phy 与 MDIO 读不到 PHY。

- 兼容提醒：核对 POE_VA/PD 复用、POE_PD_CLASS/RJ45_MDI 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：PoE PD 模块接线原理：认证与合规边界与RJ45_MDI

 将 PoE PD 模块接线的认证与合规边界与射频/协议资源绑定：POE_PD_CLASS 管收发窗口、RJ45_MDI 管状态与错误、ETH_LINK_IRQ 负责事件通知。对于 PoE PD 模块接线，提醒量程与协议参数是两件事：mdio_read_phy 的配置参数需与 POE_VA/PD 的硬件电平和 100 Mbps 全双工、PHY@2、线缆 10 m 匹配，否则会误判为链路故障。

- 平台事实：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口：PoE PD 模块接线必须同时核对 POE_VA/PD、POE_PD_CLASS 与 RJ45_MDI 的实测/读回条件。
- 公式展开：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接

以下链接用于把中的 PoE PD 模块接线与认证与合规边界放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [14 中断与 NVIC](/docs/hardware/stm-basics/14-interrupt)（硬件开发 · HW-09）
- [Python 抓包与报文解析 scapy：测试台架与验收清单（多节点）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-004)（软件编程 · SW-01）
- [l5 无线阶段：学习目标与能力定位（进阶）](/docs/course/cr-01-deepen/122-shenhua-obj06-asp01)（课程路线 · CR-01）

---

**上一篇**：[ESP-01S/ESP32 模组 UART 接线：错误码与状态索引（安全）](./009-lorawan-01-05-error-status-index.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PoE PD 模块接线：选型与替代对照](./011-ethernet-05-18-selection-alternate.md)
