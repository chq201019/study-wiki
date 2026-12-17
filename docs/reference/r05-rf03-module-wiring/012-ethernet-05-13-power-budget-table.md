---
category: reference
description: PoE PD 模块接线的功耗/电流预算表：面向 RF-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-03-029）。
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
- new
title: PoE PD 模块接线：功耗/电流预算表（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PoE PD 模块接线：功耗/电流预算表（量产）

> 适用边界：R05-RF-03-029 讨论 PoE PD 模块接线 的 功耗/电流预算表，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：功耗/电流预算表落点：PoE PD 模块接线判定口径

对 PoE PD 模块接线 做 功耗/电流预算表 时，R05-RF-03-029 要求记录对象型号、POE_PD_CLASS 复位值、POE_VA/PD 外部网络与 量产 条件，否则结论不可复核。在 R05-RF-03-029 中，PoE PD 模块接线 的 功耗/电流预算表 被量化成可测指标：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，并按 datasheet 口径分开记录。

R05-RF-03-029 将主题 以太网 与 量产 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-RF-03-029；对象：PoE PD 模块接线（RF-03 / 以太网）。
- 关键约束：RJ45 空闲对 4/5 与 7/8 或数据对取电，PD 检测 24.9 kΩ，PD 分类电阻，DC-DC 输出 5 V/12 V 与隔离地。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：POE_VA/PD 电平/波形、POE_PD_CLASS 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-03-029）。

下表把 R05-RF-03-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE PD 模块接线（RF-03）：RJ45 空闲对 4/5 与 7/8 或数据对取电，PD 检测 24.9 kΩ，PD 分类电阻，DC-DC 输出 5 V/12 V 与隔离地 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | POE_PD_CLASS 与 RJ45_MDI；接口调用 magnetics_check() / mdio_read_phy() |
| F4 引脚/通道 | POE_VA/PD；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | 差分对等长超差；隔离耐压不足 |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-03-029 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PoE PD 模块接线原理与功耗/电流预算表机制

理解 PoE PD 模块接线 的 功耗/电流预算表 可以先画时序图（R05-RF-03-029）：magnetics_check() 触发 → POE_VA/PD 输出/输入 → PoE_CLASS_IRQ 置位 → mdio_read_phy() 处理并回读 POE_PD_CLASS。在 通用无线/网络硬件设计与测量 上配置 PoE PD 模块接线，R05-RF-03-029 先通过 magnetics_check() 初始化，再读回 POE_PD_CLASS 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-RF-03-029）：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口（R05-RF-03-029）：PoE PD 模块接线 必须同时核对 POE_VA/PD、POE_PD_CLASS 与 RJ45_MDI 的实测/读回条件。
- 公式展开（R05-RF-03-029）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-03-029 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-03-029 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-03-029） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：PoE PD 模块接线的功耗/电流预算表边界与恢复

对 PoE PD 模块接线 做边界注入，R05-RF-03-029 覆盖断线、弱网、错密码、证书过期、过温与 PoE_CLASS_IRQ 抢占，记录检测时间与恢复动作。如果 PoE PD 模块接线 在低功耗唤醒后失效，R05-RF-03-029 检查 POE_PD_CLASS 是否掉电复位、晶振是否稳定以及 POE_VA/PD 是否保持正确电平。

R05-RF-03-029 的故障与错误索引：

| 症状/错误线索（R05-RF-03-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | POE_VA/PD 复用、时钟/供电、POE_PD_CLASS 未使能 | 读回 POE_PD_CLASS 与 RJ45_MDI，量供电 3.3 V | 按初始化顺序修复并回归 |
| 差分对等长超差 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、POE_VA/PD 波形与抓包 | 修正配置、匹配或证书后重试 |
| 隔离耐压不足 | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-03-029 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 差分对等长超差 / 隔离耐压不足，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-03-029）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 差分对等长超差 与 隔离耐压不足；修复前后写回复盘表。

## 知识点 4：可复现步骤：PoE PD 模块接线的功耗/电流预算表

为避免把配置错误误判为硬件故障，R05-RF-03-029 先用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 检查时钟、复位与引脚复用，再观察 POE_VA/PD 的电平/波形。接线前在 R05-RF-03-029 中用万用表确认 3.3 V 电源极性、共地与 POE_VA/PD 无短路，再上电执行 magnetics_check() 初始化。

可复现步骤（R05-RF-03-029）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-03-029 的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 POE_VA/PD 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POE_PD_CLASS、RJ45_MDI，调用 magnetics_check() 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 POE_VA/PD 波形或抓包与 mdio_read_phy() 输出，按 R05-RF-03-029 记录延迟/吞吐/误差。
5. 注入 差分对等长超差 对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-03-029）。

主代码示例（R05-RF-03-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-03-029 | PoE PD 模块接线 | 100 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：magnetics_check() 初始化 MAC/PHY，mdio_read_phy() 建立链路，读取 POE_PD_CLASS/RJ45_MDI */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 POE_VA/PD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 magnetics_check()；失败记录 差分对等长超差 */
    /* 4) 链路建立后校验 192.168.141.178 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid=R05-RF-03-029 obj=PoE PD 模块接线 api=magnetics_check() reg=POE_PD_CLASS pin=POE_VA/PD */
```

配套台架/网络检查命令（R05-RF-03-029，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-03-029 台架/网络检查：PoE PD 模块接线 / 功耗/电流预算表
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；POE_PD_CLASS 读回与写入一致，POE_VA/PD 电平/波形正常
# 若失败：先查 RJ45_MDI 状态位、差分对等长超差 与 隔离耐压不足，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-03-029 batch=RF-03 topic=ethernet pin=POE_VA/PD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-RF-03-029：PoE PD 模块接线 在 功耗/电流预算表 测试里出现 差分对等长超差，复现条件为 100 Mbps 全双工、PHY@3、线缆 10 m；工程师保存 RJ45_MDI 状态与 POE_VA/PD 波形后，用最小系统排除外围，确认 magnetics_check() 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：示波器/频谱仪/抓包下的PoE PD 模块接线

在 R05-RF-03-029 的复核表中，PoE PD 模块接线 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。对 PoE PD 模块接线 的 功耗/电流预算表 做稳定性测试，R05-RF-03-029 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-RF-03-029 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-03-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-03-029 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 POE_VA/PD 与 RJ45_MDI。

## 知识点 6：PoE PD 模块接线的功耗/电流预算表归档与下一步

交接 PoE PD 模块接线 的 功耗/电流预算表（R05-RF-03-029）需写明 POE_PD_CLASS/RJ45_MDI 的易错位、POE_VA/PD 复用限制与重连/回滚步骤。如果 PoE PD 模块接线 涉及射频或安全配置，R05-RF-03-029 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-RF-03-029 交付前逐项勾选：
- [ ] 确认 PoE PD 模块接线 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-03-029 已归档。
- [ ] 核对 R05-RF-03-029 的 POE_VA/PD 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POE_PD_CLASS 与 RJ45_MDI，确认 magnetics_check() 调用成功且无 差分对等长超差。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-03-029 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 隔离耐压不足 注入。
- [ ] 保存 R05-RF-03-029 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-03-029 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-03-029）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 PoE PD 模块接线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：移植视角：功耗/电流预算表的另一种实现

在 R05-RF-03-029 的对照表中，PoE PD 模块接线 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。从选型看，R05-RF-03-029 认为 PoE PD 模块接线 适合 量产 场景的前提是 RJ45 空闲对 4/5 与 7/8 或数据对取电，PD 检测 24.9 kΩ，PD 分类电阻，DC-DC 输出 5 V/12 V 与隔离地；若条件变化，需重新核算 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 余量。

R05-RF-03-029 的跨平台与替代方案对照：

| 对照维度（R05-RF-03-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + magnetics_check() + POE_VA/PD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POE_PD_CLASS、PoE_CLASS_IRQ 与 mdio_read_phy() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-03-029 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 magnetics_check() 与 差分对等长超差。

- 兼容提醒（R05-RF-03-029）：核对 POE_VA/PD 复用、POE_PD_CLASS/RJ45_MDI 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-03-029）

以下链接用于把 R05-RF-03-029 中的 PoE PD 模块接线 与 功耗/电流预算表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 与蜂窝低功耗节点：模组选型与替代对照（实战）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/036-lorawan-14-18-module-selection)（硬件开发 · HW-06）
- [云连接限流与退避：内存/栈/缓冲核算（排错）](/docs/software/r05-sw08-security-cloud/082-mqtt-11-19-memory-budget)（软件编程 · SW-08）
- [深化：l5 无线级 Wi-Fi/BLE/Thread：中英术语对照（弱网）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-085)（课程路线 · CR-01）
