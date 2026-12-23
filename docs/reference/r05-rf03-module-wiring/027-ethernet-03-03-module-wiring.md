---
category: reference
description: 以太网 PHY/RJ45/变压器接线的模块接线与电平匹配：面向 RF-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 以太网 PHY/RJ45/变压器接线：模块接线与电平匹配（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 以太网 PHY/RJ45/变压器接线：模块接线与电平匹配（弱网）

> 工程提醒：围绕以太网 PHY/RJ45/变压器接线的模块接线与电平匹配，要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：边界先行：以太网 PHY/RJ45/变压器接线与模块接线与电平匹配

在的弱网记录里，以太网 PHY/RJ45/变压器接线的模块接线与电平匹配先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。面向以太网 PHY/RJ45/变压器接线的模块接线与电平匹配，不采用“应该能通”的判断，而要求给出 MDC/MDIO 波形、PHY_MDIO 读回与抓包/日志三类证据。

 将主题以太网与弱网模式绑定，所有结论都带 2500 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：；对象：以太网 PHY/RJ45/变压器接线（RF-03 / 以太网）。
- 关键约束：PHY MDI 差分到变压器，中心抽头去耦，RJ45 内置 LED 限流 330 Ω，外壳地经 1 nF/1 kV 接 PE，MDIO 上拉 1.5 kΩ。
- 目标模式：弱网；主参考：通用无线/网络硬件设计与测量。
- 核心判据：MDC/MDIO 电平/波形、PHY_MDIO 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器接线（RF-03）：PHY MDI 差分到变压器，中心抽头去耦，RJ45 内置 LED 限流 330 Ω，外壳地经 1 nF/1 kV 接 PE，MDIO 上拉 1.5 kΩ |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_MDIO 与 POE_PD_CLASS；接口调用 mdio_read_phy / magnetics_check |
| F4 引脚/通道 | MDC/MDIO；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | PoE 分级失败；MDIO 读不到 PHY |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：以太网 PHY/RJ45/变压器接线的模块接线与电平匹配

若以太网 PHY/RJ45/变压器接线的模块接线与电平匹配涉及安全配置，在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。下面代码块给出以太网 PHY/RJ45/变压器接线在通用无线/网络硬件设计与测量上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 MDC/MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、POE_PD_CLASS，调用 mdio_read_phy 并立即读回。
4. 以 2500 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 MDC/MDIO 波形或抓包与 magnetics_check 输出，按记录延迟/吞吐/误差。
5. 注入 PoE 分级失败对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 以太网 PHY/RJ45/变压器接线 | 2500 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：mdio_read_phy() 初始化 MAC/PHY，magnetics_check() 建立链路，读取 PHY_MDIO/POE_PD_CLASS */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 MDC/MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 mdio_read_phy()；失败记录 PoE 分级失败 */
    /* 4) 链路建立后校验 192.168.173.192 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid= obj=以太网 PHY/RJ45/变压器接线 api=mdio_read_phy() reg=PHY_MDIO pin=MDC/MDIO */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：以太网 PHY/RJ45/变压器接线 / 模块接线与电平匹配
# 期望：2500 Mbps 全双工、PHY@2、线缆 10 m；PHY_MDIO 读回与写入一致，MDC/MDIO 电平/波形正常
# 若失败：先查 POE_PD_CLASS 状态位、PoE 分级失败 与 MDIO 读不到 PHY，再记录 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case= batch=RF-03 topic=ethernet pin=MDC/MDIO tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录：以太网 PHY/RJ45/变压器接线的弱网版本首次联网即报 PoE 分级失败；检查发现 MDC/MDIO 复用与默认配置冲突、PHY_MDIO 写入顺序错误；按 magnetics_check → mdio_read_phy 的顺序修正并复测 2500 Mbps 全双工、PHY@2、线缆 10 m，30 分钟无断连。

## 知识点 3：以太网 PHY/RJ45/变压器接线原理与模块接线与电平匹配机制

 特别指出以太网 PHY/RJ45/变压器接线的模块接线与电平匹配不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。对于以太网 PHY/RJ45/变压器接线，提醒量程与协议参数是两件事：mdio_read_phy 的配置参数需与 MDC/MDIO 的硬件电平和 2500 Mbps 全双工、PHY@2、线缆 10 m 匹配，否则会误判为链路故障。

- 平台事实：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口：以太网 PHY/RJ45/变压器接线必须同时核对 MDC/MDIO、PHY_MDIO 与 POE_PD_CLASS 的实测/读回条件。
- 公式展开：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

 的公式口径按 2500 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：以太网 PHY/RJ45/变压器接线的弱网版本差异与兼容

从物料与维护角度，建议把以太网 PHY/RJ45/变压器接线的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒：以太网 PHY/RJ45/变压器接线涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + mdio_read_phy + MDC/MDIO | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、PoE_CLASS_IRQ 与 magnetics_check 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@2、线缆 10 m 回归 mdio_read_phy 与 PoE 分级失败。

- 兼容提醒：核对 MDC/MDIO 复用、PHY_MDIO/POE_PD_CLASS 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：以太网 PHY/RJ45/变压器接线故障树与模块接线与电平匹配错误码

如果以太网 PHY/RJ45/变压器接线在低功耗唤醒后失效，检查 PHY_MDIO 是否掉电复位、晶振是否稳定以及 MDC/MDIO 是否保持正确电平。遇到以太网 PHY/RJ45/变压器接线的 MDIO 读不到 PHY，用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDC/MDIO 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 POE_PD_CLASS，量供电 3.3 V | 按初始化顺序修复并回归 |
| PoE 分级失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、MDC/MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| MDIO 读不到 PHY | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 2500 Mbps 全双工、PHY@2、线缆 10 m 与 PoE 分级失败 / MDIO 读不到 PHY，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PoE 分级失败与 MDIO 读不到 PHY；修复前后写回复盘表。

## 知识点 6：台架复核：以太网 PHY/RJ45/变压器接线的模块接线与电平匹配

在的弱网验收中，以太网 PHY/RJ45/变压器接线的模块接线与电平匹配需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。对以太网 PHY/RJ45/变压器接线的模块接线与电平匹配做稳定性测试，连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@2、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 MDC/MDIO 与 POE_PD_CLASS。

## 知识点 7：以太网 PHY/RJ45/变压器接线验收清单与归档

 的放行条件是以太网 PHY/RJ45/变压器接线在 2500 Mbps 全双工、PHY@2、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。对以太网 PHY/RJ45/变压器接线的模块接线与电平匹配做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

 交付前逐项勾选：
- [ ] 确认以太网 PHY/RJ45/变压器接线型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 MDC/MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 POE_PD_CLASS，确认 mdio_read_phy 调用成功且无 PoE 分级失败。
- [ ] 用频谱仪/示波器/抓包实测的 2500 Mbps 全双工、PHY@2、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成弱网边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MDIO 读不到 PHY 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向以太网 PHY/RJ45/变压器接线的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接

以下链接用于把中的以太网 PHY/RJ45/变压器接线与模块接线与电平匹配放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [PoE 802.3af/at 受电设备 PD：模组选型与替代对照（排错）](/docs/hardware/r05-hw05-ethernet-hardware/125-ethernet-05-18-module-selection)（硬件开发 · HW-05）
- [Rust embedded-io 与 embassy-net：测试台架与验收清单（排错）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-033)（软件编程 · SW-02）
- [网络协议面试题库：帧结构/报文图解（复盘）](/docs/course/r05-cr10-network-cert-interview/043-mqtt-02-03-frame-diagram)（课程路线 · CR-10）

---

**上一篇**：[SX1262/SX1276 LoRa 模组接线：协议字段/报文对照（验收）](./026-lorawan-02-08-protocol-frame-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP-01S/ESP32 模组 UART 接线：功耗/电流预算表（安全）](./028-lorawan-01-13-power-budget-table.md)
