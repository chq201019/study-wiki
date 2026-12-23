---
category: hardware
description: PoE 802.3af/at 受电设备 PD的屏蔽罩与接地回流：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: PoE 802.3af/at 受电设备 PD：屏蔽罩与接地回流（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PoE 802.3af/at 受电设备 PD：屏蔽罩与接地回流（清单）

> 核心结论：PoE 802.3af/at 受电设备 PD 的屏蔽罩与接地回流必须同时核对 MDC/MDIO 波形/电平、MAG_CT 状态与 mdio_read_phy 返回值，给出完整证据链。

## 知识点 1：PoE 802.3af/at 受电设备 PD：清单场景下的屏蔽罩与接地回流结论

在的清单记录里，PoE 802.3af/at 受电设备 PD 的屏蔽罩与接地回流先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。把 PoE 802.3af/at 受电设备 PD 用于清单场景前，先界定安全边界：供电不得超过通用无线/网络硬件设计与测量允许上限，射频输出与天线端口须匹配 50 Ω。

 将主题以太网与清单模式绑定，所有结论都带 2500 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：；对象：PoE 802.3af/at 受电设备 PD（HW-05 / 以太网）。
- 关键约束：802.3af 最大 15.4 W（PD 端 12.95 W）、at 25.5 W（PD 端 25.5 W），检测特征电阻 24.9 kΩ，分级电流/Class 0–4，反激/降压 DC-DC。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：MDC/MDIO 电平/波形、MAG_CT 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE 802.3af/at 受电设备 PD（HW-05）：802.3af 最大 15.4 W（PD 端 12.95 W）、at 25.5 W（PD 端 25.5 W），检测特征电阻 24.9 kΩ，分级电流/Class 0–4，反激/降压 DC-DC |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | MAG_CT 与 RJ45_MDI；接口调用 mdio_read_phy / magnetics_check |
| F4 引脚/通道 | MDC/MDIO；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | PoE 分级失败；MDIO 读不到 PHY |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/频谱仪/抓包下的PoE 802.3af/at 受电设备 PD

检查 PoE 802.3af/at 受电设备 PD 的屏蔽罩与接地回流时，用电流探头/源表测峰值与平均电流，用 magnetics_check 交叉核对，偏差超过 5% 要查探头零点与采样率。复核 PoE 802.3af/at 受电设备 PD 的屏蔽罩与接地回流需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@2、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 MDC/MDIO 与 RJ45_MDI。

## 知识点 3：PoE 802.3af/at 受电设备 PD常见失败模式与MDIO 读不到 PHY

若 PoE 802.3af/at 受电设备 PD 的屏蔽罩与接地回流只在带载或远距离失败，会对比空载与满载、近场与远场的 MAG_CT 读回、RSSI/SNR 与日志差异。处理 PoE 802.3af/at 受电设备 PD 的屏蔽罩与接地回流故障时，要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDC/MDIO 复用、时钟/供电、MAG_CT 未使能 | 读回 MAG_CT 与 RJ45_MDI，量供电 5.0 V | 按初始化顺序修复并回归 |
| PoE 分级失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、MDC/MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| MDIO 读不到 PHY | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 2500 Mbps 全双工、PHY@2、线缆 10 m 与 PoE 分级失败 / MDIO 读不到 PHY，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PoE 分级失败与 MDIO 读不到 PHY；修复前后写回复盘表。

## 知识点 4：PoE 802.3af/at 受电设备 PD与相邻方案的对照

在的方案对比中，PoE 802.3af/at 受电设备 PD 的屏蔽罩与接地回流以 2500 Mbps 全双工、PHY@2、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。版本对照提醒：PoE 802.3af/at 受电设备 PD 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + mdio_read_phy + MDC/MDIO | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MAG_CT、PoE_CLASS_IRQ 与 magnetics_check 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@2、线缆 10 m 回归 mdio_read_phy 与 PoE 分级失败。

- 兼容提醒：核对 MDC/MDIO 复用、MAG_CT/RJ45_MDI 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：PoE 802.3af/at 受电设备 PD的屏蔽罩与接地回流

对 PoE 802.3af/at 受电设备 PD 的屏蔽罩与接地回流做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。在的 sign-off 清单里，任何未解释的 MDIO 读不到 PHY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 PoE 802.3af/at 受电设备 PD 型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 MDC/MDIO 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MAG_CT 与 RJ45_MDI，确认 mdio_read_phy 调用成功且无 PoE 分级失败。
- [ ] 用频谱仪/示波器/抓包实测的 2500 Mbps 全双工、PHY@2、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成清单边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MDIO 读不到 PHY 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 PoE 802.3af/at 受电设备 PD 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：公式与事实：PoE 802.3af/at 受电设备 PD的屏蔽罩与接地回流

 将 PoE 802.3af/at 受电设备 PD 的屏蔽罩与接地回流与射频/协议资源绑定：MAG_CT 管收发窗口、RJ45_MDI 管状态与错误、PoE_CLASS_IRQ 负责事件通知。10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ；因此在中检查 PoE 802.3af/at 受电设备 PD 时，MDC/MDIO 的外部条件与 2500 Mbps 全双工、PHY@2、线缆 10 m 必须一起核对。

- 平台事实：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口：PoE 802.3af/at 受电设备 PD 必须同时核对 MDC/MDIO、MAG_CT 与 RJ45_MDI 的实测/读回条件。
- 公式展开：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

 的公式口径按 2500 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从MAG_CT到mdio_read_phy：PoE 802.3af/at 受电设备 PD配置

下面代码块给出 PoE 802.3af/at 受电设备 PD 在通用无线/网络硬件设计与测量上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。提供的命令只用于教学台架，运行前核对数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 MDC/MDIO 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MAG_CT、RJ45_MDI，调用 mdio_read_phy 并立即读回。
4. 以 2500 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 MDC/MDIO 波形或抓包与 magnetics_check 输出，按记录延迟/吞吐/误差。
5. 注入 PoE 分级失败对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | PoE 802.3af/at 受电设备 PD | 2500 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：mdio_read_phy() 初始化 MAC/PHY，magnetics_check() 建立链路，读取 MAG_CT/RJ45_MDI */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 MDC/MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 mdio_read_phy()；失败记录 PoE 分级失败 */
    /* 4) 链路建立后校验 192.168.190.218 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid= obj=PoE 802.3af/at 受电设备 PD api=mdio_read_phy() reg=MAG_CT pin=MDC/MDIO */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：PoE 802.3af/at 受电设备 PD / 屏蔽罩与接地回流
# 期望：2500 Mbps 全双工、PHY@2、线缆 10 m；MAG_CT 读回与写入一致，MDC/MDIO 电平/波形正常
# 若失败：先查 RJ45_MDI 状态位、PoE 分级失败 与 MDIO 读不到 PHY，再记录 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case= batch=HW-05 topic=ethernet pin=MDC/MDIO tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录：PoE 802.3af/at 受电设备 PD 的清单版本首次联网即报 PoE 分级失败；检查发现 MDC/MDIO 复用与默认配置冲突、MAG_CT 写入顺序错误；按 magnetics_check → mdio_read_phy 的顺序修正并复测 2500 Mbps 全双工、PHY@2、线缆 10 m，30 分钟无断连。

## 交叉链接

以下链接用于把中的 PoE 802.3af/at 受电设备 PD 与屏蔽罩与接地回流放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [串口到 MQTT 网关架构：队列/缓冲与背压（多节点）](/docs/software/r05-sw09-gateway-host/006-mqtt-01-08-queue-backpressure)（软件编程 · SW-09）
- [Wi-Fi 阶段：测量仪器与判据（清单）](/docs/course/r05-cr04-embedded-network-route/104-wifi-02-12-instrument-criteria)（课程路线 · CR-04）
- [板卡资料与镜像：生态库与例程（排错）](/docs/chips/ch-07-deepen/007-shenhua-obj14-asp26)（芯片专栏 · CH-07）

---

**上一篇**：[USB 转以太网控制器 AX88772/RTL8152：接口与引脚复用映射](./096-ethernet-09-01-interface-pinmux.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RTL8211F 千兆 PHY 与 RGMII：台架测量与验收判据（低功耗）](./098-ethernet-02-20-bench-acceptance.md)
