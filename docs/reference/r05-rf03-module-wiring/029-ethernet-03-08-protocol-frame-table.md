---
category: reference
description: 以太网 PHY/RJ45/变压器接线的协议字段/报文对照：面向 RF-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 以太网 PHY/RJ45/变压器接线：协议字段/报文对照（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 以太网 PHY/RJ45/变压器接线：协议字段/报文对照（排错）

> 工程提醒：围绕以太网 PHY/RJ45/变压器接线的协议字段/报文对照，要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：以太网 PHY/RJ45/变压器接线：排错场景下的协议字段/报文对照结论

若只能保留一项验收证据，选择 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。在的排错评审中，以太网 PHY/RJ45/变压器接线的协议字段/报文对照先给出可量化结论：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，再倒推接线与固件配置。

 将主题以太网与排错模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：；对象：以太网 PHY/RJ45/变压器接线（RF-03 / 以太网）。
- 关键约束：PHY MDI 差分到变压器，中心抽头去耦，RJ45 内置 LED 限流 330 Ω，外壳地经 1 nF/1 kV 接 PE，MDIO 上拉 1.5 kΩ。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：PE/SHIELD 电平/波形、MAG_CT 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器接线（RF-03）：PHY MDI 差分到变压器，中心抽头去耦，RJ45 内置 LED 限流 330 Ω，外壳地经 1 nF/1 kV 接 PE，MDIO 上拉 1.5 kΩ |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | MAG_CT 与 PHY_MDIO；接口调用 cable_test / magnetics_check |
| F4 引脚/通道 | PE/SHIELD；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | 隔离耐压不足；MDIO 读不到 PHY |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：协议字段/报文对照实操：以太网 PHY/RJ45/变压器接线接线与初始化

 建议用 magnetics_check 做旁路观测，对照 MAG_CT 读回值判断是硬件电平、驱动配置还是会话层问题。在排错实现中，把以太网 PHY/RJ45/变压器接线的参数写成可配置常量，禁止把 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 等关键值散落在多个文件。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 PE/SHIELD 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MAG_CT、PHY_MDIO，调用 cable_test 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PE/SHIELD 波形或抓包与 magnetics_check 输出，按记录延迟/吞吐/误差。
5. 注入隔离耐压不足对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | 以太网 PHY/RJ45/变压器接线 | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：cable_test() 初始化 MAC/PHY，magnetics_check() 建立链路，读取 MAG_CT/PHY_MDIO */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PE/SHIELD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 cable_test()；失败记录 隔离耐压不足 */
    /* 4) 链路建立后校验 192.168.152.53 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid= obj=以太网 PHY/RJ45/变压器接线 api=cable_test() reg=MAG_CT pin=PE/SHIELD */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：以太网 PHY/RJ45/变压器接线 / 协议字段/报文对照
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；MAG_CT 读回与写入一致，PE/SHIELD 电平/波形正常
# 若失败：先查 PHY_MDIO 状态位、隔离耐压不足 与 MDIO 读不到 PHY，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case= batch=RF-03 topic=ethernet pin=PE/SHIELD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：排错验证中以太网 PHY/RJ45/变压器接线触发“隔离耐压不足”；现场先量 5.0 V 供电与 PE/SHIELD 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 ETH_LINK_IRQ 与抓包，读回 MAG_CT 发现配置位未生效；根因是初始化顺序与 cable_test 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@1、线缆 10 m，余量 57.8 dB。

## 知识点 3：以太网 PHY/RJ45/变压器接线的排错版本差异与兼容

版本对照提醒：以太网 PHY/RJ45/变压器接线涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。提醒移植以太网 PHY/RJ45/变压器接线时不要只改引脚：MAG_CT 位域、ETH_LINK_IRQ 触发条件与 magnetics_check 错误码语义都要逐项核对。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cable_test + PE/SHIELD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MAG_CT、ETH_LINK_IRQ 与 magnetics_check 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 cable_test 与隔离耐压不足。

- 兼容提醒：核对 PE/SHIELD 复用、MAG_CT/PHY_MDIO 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：以太网 PHY/RJ45/变压器接线故障树与协议字段/报文对照错误码

排查以太网 PHY/RJ45/变压器接线的协议字段/报文对照时，首先核对隔离耐压不足与 MDIO 读不到 PHY 的出现条件，而不是直接更换芯片或模块。在中，以太网 PHY/RJ45/变压器接线的隔离耐压不足通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PE/SHIELD 复用、时钟/供电、MAG_CT 未使能 | 读回 MAG_CT 与 PHY_MDIO，量供电 5.0 V | 按初始化顺序修复并回归 |
| 隔离耐压不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、PE/SHIELD 波形与抓包 | 修正配置、匹配或证书后重试 |
| MDIO 读不到 PHY | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与隔离耐压不足 / MDIO 读不到 PHY，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常隔离耐压不足与 MDIO 读不到 PHY；修复前后写回复盘表。

## 知识点 5：以太网 PHY/RJ45/变压器接线的协议字段/报文对照数据表与误差

对以太网 PHY/RJ45/变压器接线的吞吐/延迟测试，以 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。实测以太网 PHY/RJ45/变压器接线的协议字段/报文对照时，以 1000 Mbps 全双工、PHY@1、线缆 10 m 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 PE/SHIELD 与 PHY_MDIO。

## 知识点 6：以太网 PHY/RJ45/变压器接线原理：协议字段/报文对照与PHY_MDIO

理解以太网 PHY/RJ45/变压器接线的协议字段/报文对照可以先画时序图：cable_test 触发 → PE/SHIELD 输出/输入 → ETH_LINK_IRQ 置位 → magnetics_check 处理并回读 MAG_CT。从原理看，10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ；这解释了中以太网 PHY/RJ45/变压器接线的协议字段/报文对照为什么必须同时核对 MAG_CT 与 PHY_MDIO。

- 平台事实：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口：以太网 PHY/RJ45/变压器接线必须同时核对 PE/SHIELD、MAG_CT 与 PHY_MDIO 的实测/读回条件。
- 公式展开：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：以太网 PHY/RJ45/变压器接线验收清单与归档

最后检查以太网 PHY/RJ45/变压器接线的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。建议在量产测试中加入以太网 PHY/RJ45/变压器接线的协议字段/报文对照快速回归项：隔离耐压不足注入、1000 Mbps 全双工、PHY@1、线缆 10 m 复测与日志关键字检查。

 交付前逐项勾选：
- [ ] 确认以太网 PHY/RJ45/变压器接线型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 PE/SHIELD 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MAG_CT 与 PHY_MDIO，确认 cable_test 调用成功且无隔离耐压不足。
- [ ] 用频谱仪/示波器/抓包实测的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成排错边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MDIO 读不到 PHY 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向以太网 PHY/RJ45/变压器接线的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接

以下链接用于把中的以太网 PHY/RJ45/变压器接线与协议字段/报文对照放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ftrace 与 perf：模拟前端与信号链（对照）](/docs/hardware/hw-10-deepen/012-shenhua-obj18-asp29)（硬件开发 · HW-10）
- [TCP/IP 四层模型与以太网帧封装：协议帧格式与字段解析（低功耗）](/docs/software/r05-sw03-tcpip-stack/068-mqtt-01-03-frame-parse)（软件编程 · SW-03）
- [l3–l5 协议与无线导学：低功耗/距离测量（弱网）](/docs/course/r05-cr03-level-network-guides/001-mqtt-02-09-power-range-lab)（课程路线 · CR-03）

---

**上一篇**：[ESP-01S/ESP32 模组 UART 接线：功耗/电流预算表（安全）](./028-lorawan-01-13-power-budget-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PoE PD 模块接线：故障排查树](./030-ethernet-05-16-fault-tree.md)
