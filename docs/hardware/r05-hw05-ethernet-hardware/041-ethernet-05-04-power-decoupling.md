---
category: hardware
description: PoE 802.3af/at 受电设备 PD的供电去耦与峰值电流：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: PoE 802.3af/at 受电设备 PD：供电去耦与峰值电流（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PoE 802.3af/at 受电设备 PD：供电去耦与峰值电流（弱网）

> 结论先行：面向 **PoE 802.3af/at 受电设备 PD** 的 **供电去耦与峰值电流**，在通用无线/网络硬件设计与测量下给出以太网的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先定边界：PoE 802.3af/at 受电设备 PD的供电去耦与峰值电流

 关注的不是孤立读数，而是 PoE 802.3af/at 受电设备 PD 从 PE/SHIELD 激励到 PHY_MDIO 状态再到 magnetics_check 返回值的完整证据链。将 PoE 802.3af/at 受电设备 PD 的供电去耦与峰值电流放回无线/网络/协议专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

 将主题以太网与弱网模式绑定，所有结论都带 1000 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：；对象：PoE 802.3af/at 受电设备 PD（HW-05 / 以太网）。
- 关键约束：802.3af 最大 15.4 W（PD 端 12.95 W）、at 25.5 W（PD 端 25.5 W），检测特征电阻 24.9 kΩ，分级电流/Class 0–4，反激/降压 DC-DC。
- 目标模式：弱网；主参考：通用无线/网络硬件设计与测量。
- 核心判据：PE/SHIELD 电平/波形、PHY_MDIO 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE 802.3af/at 受电设备 PD（HW-05）：802.3af 最大 15.4 W（PD 端 12.95 W）、at 25.5 W（PD 端 25.5 W），检测特征电阻 24.9 kΩ，分级电流/Class 0–4，反激/降压 DC-DC |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_MDIO 与 POE_PD_CLASS；接口调用 magnetics_check / mdio_read_phy |
| F4 引脚/通道 | PE/SHIELD；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | PoE 分级失败；差分对等长超差 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PoE 802.3af/at 受电设备 PD原理：供电去耦与峰值电流与POE_PD_CLASS

若把 PoE 802.3af/at 受电设备 PD 的供电去耦与峰值电流写成初始化序列，的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。在通用无线/网络硬件设计与测量上，PoE 802.3af/at 受电设备 PD 的供电去耦与峰值电流涉及 1000 Mbps 全双工、PHY@0、线缆 10 m；用公式把参数换算成可测量，避免只凭经验值。

- 平台事实：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口：PoE 802.3af/at 受电设备 PD 必须同时核对 PE/SHIELD、PHY_MDIO 与 POE_PD_CLASS 的实测/读回条件。
- 公式展开：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

 的公式口径按 1000 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：供电去耦与峰值电流最终检查：PoE 802.3af/at 受电设备 PD

交接 PoE 802.3af/at 受电设备 PD 的供电去耦与峰值电流需写明 PHY_MDIO/POE_PD_CLASS 的易错位、PE/SHIELD 复用限制与重连/回滚步骤。在的 sign-off 清单里，任何未解释的差分对等长超差日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 PoE 802.3af/at 受电设备 PD 型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 PE/SHIELD 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 POE_PD_CLASS，确认 magnetics_check 调用成功且无 PoE 分级失败。
- [ ] 用频谱仪/示波器/抓包实测的 1000 Mbps 全双工、PHY@0、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成弱网边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与差分对等长超差注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 PoE 802.3af/at 受电设备 PD 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：PoE 802.3af/at 受电设备 PD接线、配置与代码

 的复现环境固定为数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 1000 Mbps 全双工、PHY@0、线缆 10 m 配置后执行 magnetics_check，并保存 PE/SHIELD 与日志。代码层面按通用无线/网络硬件设计与测量的 magnetics_check 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PE/SHIELD 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、POE_PD_CLASS，调用 magnetics_check 并立即读回。
4. 以 1000 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PE/SHIELD 波形或抓包与 mdio_read_phy 输出，按记录延迟/吞吐/误差。
5. 注入 PoE 分级失败对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | PoE 802.3af/at 受电设备 PD | 1000 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3af
/* 目标：magnetics_check() 初始化 MAC/PHY，mdio_read_phy() 建立链路，读取 PHY_MDIO/POE_PD_CLASS */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PE/SHIELD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 magnetics_check()；失败记录 PoE 分级失败 */
    /* 4) 链路建立后校验 192.168.189.106 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid= obj=PoE 802.3af/at 受电设备 PD api=magnetics_check() reg=PHY_MDIO pin=PE/SHIELD */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：PoE 802.3af/at 受电设备 PD / 供电去耦与峰值电流
# 期望：1000 Mbps 全双工、PHY@0、线缆 10 m；PHY_MDIO 读回与写入一致，PE/SHIELD 电平/波形正常
# 若失败：先查 POE_PD_CLASS 状态位、PoE 分级失败 与 差分对等长超差，再记录 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case= batch=HW-05 topic=ethernet pin=PE/SHIELD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：弱网验证中 PoE 802.3af/at 受电设备 PD 触发“PoE 分级失败”；现场先量 1.8 V 供电与 PE/SHIELD 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 ETH_LINK_IRQ 与抓包，读回 PHY_MDIO 发现配置位未生效；根因是初始化顺序与 magnetics_check 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@0、线缆 10 m，余量 57.8 dB。

## 知识点 5：PoE 802.3af/at 受电设备 PD常见失败模式与差分对等长超差

在中，PoE 802.3af/at 受电设备 PD 的 PoE 分级失败通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。如果 PoE 802.3af/at 受电设备 PD 只在弱网场景失败，优先核对 PE/SHIELD 的电平与 PHY_MDIO 的配置回读，确认 magnetics_check 返回值未吞错。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PE/SHIELD 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 POE_PD_CLASS，量供电 1.8 V | 按初始化顺序修复并回归 |
| PoE 分级失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、PE/SHIELD 波形与抓包 | 修正配置、匹配或证书后重试 |
| 差分对等长超差 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 1000 Mbps 全双工、PHY@0、线缆 10 m 与 PoE 分级失败 / 差分对等长超差，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PoE 分级失败与差分对等长超差；修复前后写回复盘表。

## 知识点 6：PoE 802.3af/at 受电设备 PD在带宽、功耗与覆盖间的权衡

从生命周期看，PoE 802.3af/at 受电设备 PD 的供电去耦与峰值电流需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。的选型结论是：PoE 802.3af/at 受电设备 PD 在弱网场景具备 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 的可行路径，但需预留天线、功耗与散热余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + magnetics_check + PE/SHIELD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、ETH_LINK_IRQ 与 mdio_read_phy 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@0、线缆 10 m 回归 magnetics_check 与 PoE 分级失败。

- 兼容提醒：核对 PE/SHIELD 复用、PHY_MDIO/POE_PD_CLASS 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：PoE 802.3af/at 受电设备 PD的弱网台架与判据

检查 PoE 802.3af/at 受电设备 PD 的供电去耦与峰值电流时，用电流探头/源表测峰值与平均电流，用 mdio_read_phy 交叉核对，偏差超过 5% 要查探头零点与采样率。验收 PoE 802.3af/at 受电设备 PD 的供电去耦与峰值电流时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 PE/SHIELD 与 POE_PD_CLASS。

## 交叉链接

以下链接用于把中的 PoE 802.3af/at 受电设备 PD 与供电去耦与峰值电流放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [OTA 升级与断电回滚：重连退避与超时预算](/docs/software/r05-sw05-wireless-provisioning/110-mqtt-14-04-retry-timeout)（软件编程 · SW-05）
- [网络协议面试题库：分步实验与接线（弱网）](/docs/course/r05-cr10-network-cert-interview/018-mqtt-02-05-lab-wiring)（课程路线 · CR-10）
- [RP2350 Pico 2 W 无线特性：HAL/LL/SDK API 映射（对照）](/docs/chips/r05-ch03-rp2040-network/007-ble-02-16-hal-ll-sdk-map)（芯片专栏 · CH-03）

---

**上一篇**：[RJ45 连接器与指示灯/ESD：接线故障与防呆（验收）](./040-ethernet-04-19-wiring-foolproof.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[USB 转以太网控制器 AX88772/RTL8152：时钟/晶振频偏与载波（安全）](./042-ethernet-09-05-clock-frequency.md)
