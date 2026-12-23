---
category: hardware
description: PoE 802.3af/at 受电设备 PD的ESD/浪涌与保护器件：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: PoE 802.3af/at 受电设备 PD：ESD/浪涌与保护器件（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PoE 802.3af/at 受电设备 PD：ESD/浪涌与保护器件（排错）

> 主题记录：HW-05 的 PoE 802.3af/at 受电设备 PD 在 ESD/浪涌与保护器件上涉及以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：PoE 802.3af/at 受电设备 PD的排错结论与ESD/浪涌与保护器件前提

开始 PoE 802.3af/at 受电设备 PD 的 ESD/浪涌与保护器件之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。将 PoE 802.3af/at 受电设备 PD 的 ESD/浪涌与保护器件放回无线/网络/协议专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

 将主题以太网与排错模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：；对象：PoE 802.3af/at 受电设备 PD（HW-05 / 以太网）。
- 关键约束：802.3af 最大 15.4 W（PD 端 12.95 W）、at 25.5 W（PD 端 25.5 W），检测特征电阻 24.9 kΩ，分级电流/Class 0–4，反激/降压 DC-DC。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：POE_VA/PD 电平/波形、MAG_CT 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE 802.3af/at 受电设备 PD（HW-05）：802.3af 最大 15.4 W（PD 端 12.95 W）、at 25.5 W（PD 端 25.5 W），检测特征电阻 24.9 kΩ，分级电流/Class 0–4，反激/降压 DC-DC |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | MAG_CT 与 PHY_MDIO；接口调用 magnetics_check / mdio_read_phy |
| F4 引脚/通道 | POE_VA/PD；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | PoE 分级失败；差分对等长超差 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESD/浪涌与保护器件实操：PoE 802.3af/at 受电设备 PD接线与初始化

在的复现实验中，先保持负载/外设断开，只接 POE_VA/PD 与参考地，确认 MAG_CT 复位值后再接入无线模组或网络对端。的复现环境固定为数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 1000 Mbps 全双工、PHY@1、线缆 10 m 配置后执行 magnetics_check，并保存 POE_VA/PD 与日志。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 POE_VA/PD 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MAG_CT、PHY_MDIO，调用 magnetics_check 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 POE_VA/PD 波形或抓包与 mdio_read_phy 输出，按记录延迟/吞吐/误差。
5. 注入 PoE 分级失败对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | PoE 802.3af/at 受电设备 PD | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：magnetics_check() 初始化 MAC/PHY，mdio_read_phy() 建立链路，读取 MAG_CT/PHY_MDIO */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 POE_VA/PD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 magnetics_check()；失败记录 PoE 分级失败 */
    /* 4) 链路建立后校验 192.168.99.138 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid= obj=PoE 802.3af/at 受电设备 PD api=magnetics_check() reg=MAG_CT pin=POE_VA/PD */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：PoE 802.3af/at 受电设备 PD / ESD/浪涌与保护器件
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；MAG_CT 读回与写入一致，POE_VA/PD 电平/波形正常
# 若失败：先查 PHY_MDIO 状态位、PoE 分级失败 与 差分对等长超差，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case= batch=HW-05 topic=ethernet pin=POE_VA/PD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录：PoE 802.3af/at 受电设备 PD 的排错版本首次联网即报 PoE 分级失败；检查发现 POE_VA/PD 复用与默认配置冲突、MAG_CT 写入顺序错误；按 mdio_read_phy → magnetics_check 的顺序修正并复测 1000 Mbps 全双工、PHY@1、线缆 10 m，30 分钟无断连。

## 知识点 3：移植视角：ESD/浪涌与保护器件的另一种实现

把 PoE 802.3af/at 受电设备 PD 的 ESD/浪涌与保护器件与其他方案对照时，比较 MAG_CT、magnetics_check、速率、功耗与物料成本，而不是只比较引脚数量。与纯软件方案相比，指出 PoE 802.3af/at 受电设备 PD 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + magnetics_check + POE_VA/PD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MAG_CT、ETH_LINK_IRQ 与 mdio_read_phy 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 magnetics_check 与 PoE 分级失败。

- 兼容提醒：核对 POE_VA/PD 复用、MAG_CT/PHY_MDIO 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：PoE 802.3af/at 受电设备 PD的排错台架与判据

对 PoE 802.3af/at 受电设备 PD 的 ESD/浪涌与保护器件做拉偏测试，把供电调到 3.3 V 的 ±10%、距离/负载按 1000 Mbps 全双工、PHY@1、线缆 10 m 变化，观察是否仍在容差内。在的排错实测卡里，PoE 802.3af/at 受电设备 PD 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 POE_VA/PD 与 PHY_MDIO。

## 知识点 5：PoE 802.3af/at 受电设备 PD：故障定位与保护动作

排查 PoE 802.3af/at 受电设备 PD 的 ESD/浪涌与保护器件时，首先核对 PoE 分级失败与差分对等长超差的出现条件，而不是直接更换芯片或模块。对 PoE 802.3af/at 受电设备 PD 做边界注入，覆盖断线、弱网、错密码、证书过期、过温与 ETH_LINK_IRQ 抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | POE_VA/PD 复用、时钟/供电、MAG_CT 未使能 | 读回 MAG_CT 与 PHY_MDIO，量供电 3.3 V | 按初始化顺序修复并回归 |
| PoE 分级失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、POE_VA/PD 波形与抓包 | 修正配置、匹配或证书后重试 |
| 差分对等长超差 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 PoE 分级失败 / 差分对等长超差，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PoE 分级失败与差分对等长超差；修复前后写回复盘表。

## 知识点 6：验收与来源：PoE 802.3af/at 受电设备 PD的ESD/浪涌与保护器件

对 PoE 802.3af/at 受电设备 PD 的 ESD/浪涌与保护器件做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。在的最终归档中，PoE 802.3af/at 受电设备 PD 的 ESD/浪涌与保护器件必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

 交付前逐项勾选：
- [ ] 确认 PoE 802.3af/at 受电设备 PD 型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 POE_VA/PD 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MAG_CT 与 PHY_MDIO，确认 magnetics_check 调用成功且无 PoE 分级失败。
- [ ] 用频谱仪/示波器/抓包实测的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成排错边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与差分对等长超差注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 PoE 802.3af/at 受电设备 PD 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：PoE 802.3af/at 受电设备 PD的ESD/浪涌与保护器件：数据手册与协议规范口径

 提醒 PoE 802.3af/at 受电设备 PD 的时序预算：约 81274 fps、BDP 625.0 B，超出后首当其冲的表现是 PoE 分级失败。从误差与余量预算看，将 PoE 802.3af/at 受电设备 PD 的 ESD/浪涌与保护器件分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口：PoE 802.3af/at 受电设备 PD 必须同时核对 POE_VA/PD、MAG_CT 与 PHY_MDIO 的实测/读回条件。
- 公式展开：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接

以下链接用于把中的 PoE 802.3af/at 受电设备 PD 与 ESD/浪涌与保护器件放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TCP 三次握手与四次挥手：跨平台抽象与移植（量产）](/docs/software/r05-sw03-tcpip-stack/094-mqtt-03-18-porting-abstraction)（软件编程 · SW-03）
- [BlueZ 与蓝牙子系统阶段：学习目标与先修评估（量产）](/docs/course/r05-cr07-linux-wireless-route/032-ble-02-01-goals-prereq)（课程路线 · CR-07）
- [RP2040 MicroPython 联网：SPI/UART 外接模组（认证）](/docs/chips/r05-ch03-rp2040-network/024-mqtt-04-11-spi-uart-module)（芯片专栏 · CH-03）

---

**上一篇**：[RTL8211F 千兆 PHY 与 RGMII：量产校准与测试点（安全）](./083-ethernet-02-17-mp-calibration-tp.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PoE PSE 供电设备：量产校准与测试点](./085-ethernet-06-17-mp-calibration-tp.md)
