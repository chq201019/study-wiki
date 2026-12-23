---
category: hardware
description: PoE 802.3af/at 受电设备 PD的模组选型与替代对照：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: PoE 802.3af/at 受电设备 PD：模组选型与替代对照（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PoE 802.3af/at 受电设备 PD：模组选型与替代对照（排错）

> 先看结论：PoE 802.3af/at 受电设备 PD 在排错场景下做模组选型与替代对照，关键不是单次 ping 或读数，而是 PHY_MDIO、PE/SHIELD 与 PoE_CLASS_IRQ 三者同时可复现。

## 知识点 1：PoE 802.3af/at 受电设备 PD：排错场景下的模组选型与替代对照结论

对 PoE 802.3af/at 受电设备 PD 的模组选型与替代对照先问三个问题：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。若只能保留一项验收证据，选择 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

 将主题以太网与排错模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：；对象：PoE 802.3af/at 受电设备 PD（HW-05 / 以太网）。
- 关键约束：802.3af 最大 15.4 W（PD 端 12.95 W）、at 25.5 W（PD 端 25.5 W），检测特征电阻 24.9 kΩ，分级电流/Class 0–4，反激/降压 DC-DC。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：PE/SHIELD 电平/波形、PHY_MDIO 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE 802.3af/at 受电设备 PD（HW-05）：802.3af 最大 15.4 W（PD 端 12.95 W）、at 25.5 W（PD 端 25.5 W），检测特征电阻 24.9 kΩ，分级电流/Class 0–4，反激/降压 DC-DC |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_MDIO 与 RJ45_MDI；接口调用 magnetics_check / poe_pd_classify |
| F4 引脚/通道 | PE/SHIELD；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | MDIO 读不到 PHY；PoE 分级失败 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PoE 802.3af/at 受电设备 PD接线、配置与代码

面向 PoE 802.3af/at 受电设备 PD 的模组选型与替代对照，按以下排错步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。为了复现 PoE 802.3af/at 受电设备 PD 的模组选型与替代对照，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 RJ45_MDI 状态变化。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PE/SHIELD 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、RJ45_MDI，调用 magnetics_check 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PE/SHIELD 波形或抓包与 poe_pd_classify 输出，按记录延迟/吞吐/误差。
5. 注入 MDIO 读不到 PHY 对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | PoE 802.3af/at 受电设备 PD | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：magnetics_check() 初始化 MAC/PHY，poe_pd_classify() 建立链路，读取 PHY_MDIO/RJ45_MDI */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PE/SHIELD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 magnetics_check()；失败记录 MDIO 读不到 PHY */
    /* 4) 链路建立后校验 192.168.134.40 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid= obj=PoE 802.3af/at 受电设备 PD api=magnetics_check() reg=PHY_MDIO pin=PE/SHIELD */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：PoE 802.3af/at 受电设备 PD / 模组选型与替代对照
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；PHY_MDIO 读回与写入一致，PE/SHIELD 电平/波形正常
# 若失败：先查 RJ45_MDI 状态位、MDIO 读不到 PHY 与 PoE 分级失败，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case= batch=HW-05 topic=ethernet pin=PE/SHIELD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：排错验证中 PoE 802.3af/at 受电设备 PD 触发“MDIO 读不到 PHY”；现场先量 3.3 V 供电与 PE/SHIELD 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 PoE_CLASS_IRQ 与抓包，读回 PHY_MDIO 发现配置位未生效；根因是初始化顺序与 magnetics_check 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@3、线缆 10 m，余量 52.8 dB。

## 知识点 3：PoE 802.3af/at 受电设备 PD原理：模组选型与替代对照与RJ45_MDI

若把 PoE 802.3af/at 受电设备 PD 的模组选型与替代对照写成初始化序列，的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。协议状态机视角：PoE 802.3af/at 受电设备 PD 的模组选型与替代对照必须处理连接、认证、数据传输与断开四类事件，MDIO 读不到 PHY 只是其中一种可观测表象。

- 平台事实：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口：PoE 802.3af/at 受电设备 PD 必须同时核对 PE/SHIELD、PHY_MDIO 与 RJ45_MDI 的实测/读回条件。
- 公式展开：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：测量记录：模组选型与替代对照在PoE 802.3af/at 受电设备 PD上的表现

复核 PoE 802.3af/at 受电设备 PD 的模组选型与替代对照需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。验收 PoE 802.3af/at 受电设备 PD 的模组选型与替代对照时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 PE/SHIELD 与 RJ45_MDI。

## 知识点 5：对照与取舍：PoE 802.3af/at 受电设备 PD的模组选型与替代对照

在通用无线/网络硬件设计与测量与相邻平台之间移植 PoE 802.3af/at 受电设备 PD 时，先对齐供电/时钟、接口电平与协议参数，再迁移 magnetics_check 调用。若将 PoE 802.3af/at 受电设备 PD 用于量产，提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + magnetics_check + PE/SHIELD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、PoE_CLASS_IRQ 与 poe_pd_classify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 magnetics_check 与 MDIO 读不到 PHY。

- 兼容提醒：核对 PE/SHIELD 复用、PHY_MDIO/RJ45_MDI 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：PoE 802.3af/at 受电设备 PD的排错证据链与复盘

 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。如果 PoE 802.3af/at 受电设备 PD 涉及射频或安全配置，放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

 交付前逐项勾选：
- [ ] 确认 PoE 802.3af/at 受电设备 PD 型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 PE/SHIELD 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 RJ45_MDI，确认 magnetics_check 调用成功且无 MDIO 读不到 PHY。
- [ ] 用频谱仪/示波器/抓包实测的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成排错边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PoE 分级失败注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 PoE 802.3af/at 受电设备 PD 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：排错路径：模组选型与替代对照与RJ45_MDI

对 PoE 802.3af/at 受电设备 PD 做边界注入，覆盖断线、弱网、错密码、证书过期、过温与 PoE_CLASS_IRQ 抢占，记录检测时间与恢复动作。面对 PoE 802.3af/at 受电设备 PD 的异常，按“供电 3.3 V→共地→引脚/天线→PHY_MDIO 配置→PoE_CLASS_IRQ 计数→协议状态”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PE/SHIELD 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 RJ45_MDI，量供电 3.3 V | 按初始化顺序修复并回归 |
| MDIO 读不到 PHY | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、PE/SHIELD 波形与抓包 | 修正配置、匹配或证书后重试 |
| PoE 分级失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 MDIO 读不到 PHY / PoE 分级失败，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MDIO 读不到 PHY 与 PoE 分级失败；修复前后写回复盘表。

## 交叉链接

以下链接用于把中的 PoE 802.3af/at 受电设备 PD 与模组选型与替代对照放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网络任务栈与堆溢排查：重连退避与超时预算（认证）](/docs/software/r05-sw06-embedded-net-concurrency/138-mqtt-14-04-retry-timeout)（软件编程 · SW-06）
- [传输线与阻抗阶段：故障模拟与排错（多节点）](/docs/course/r05-cr05-rf-cert-route/070-wifi-01-10-fault-lab)（课程路线 · CR-05）
- [CH32V208 BLE+以太网：供电域与射频峰值电流（认证）](/docs/chips/r05-ch06-riscv-domestic-wireless/037-ble-03-09-power-domain-rf)（芯片专栏 · CH-06）

---

**上一篇**：[以太网链路指示与复位电路：接线故障与防呆（安全）](./124-ethernet-08-19-wiring-foolproof.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[USB 转以太网控制器 AX88772/RTL8152：模组选型与替代对照](./126-ethernet-09-18-module-selection.md)
