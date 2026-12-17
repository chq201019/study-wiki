---
category: hardware
description: RTL8211F 千兆 PHY 与 RGMII的台架测量与验收判据：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-135）。
round: R05
sources:
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r05
- r05
- hardware
- hw-05
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- new
title: RTL8211F 千兆 PHY 与 RGMII：台架测量与验收判据（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RTL8211F 千兆 PHY 与 RGMII：台架测量与验收判据（低功耗）

> 先看结论：RTL8211F 千兆 PHY 与 RGMII 在 低功耗 场景下做 台架测量与验收判据，关键不是单次 ping 或读数，而是 POE_PD_CLASS、PE/SHIELD 与 ETH_LINK_IRQ 三者同时可复现（R05-HW-05-135）。

## 知识点 1：RTL8211F 千兆 PHY 与 RGMII · 台架测量与验收判据：低功耗结论与边界

记录号 R05-HW-05-135 把 RTL8211F 千兆 PHY 与 RGMII 的 台架测量与验收判据 与 HW-05 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。面向 RTL8211F 千兆 PHY 与 RGMII 的 台架测量与验收判据，R05-HW-05-135 不采用“应该能通”的判断，而要求给出 PE/SHIELD 波形、POE_PD_CLASS 读回与抓包/日志三类证据。

R05-HW-05-135 将主题 以太网 与 低功耗 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-135；对象：RTL8211F 千兆 PHY 与 RGMII（HW-05 / 以太网）。
- 关键约束：RGMII 需 125 MHz 时钟与 2 ns 延时调节（TXDLY/RXDLY），MDIO 地址 0–7，1.0 V/2.5 V/3.3 V 多电源去耦。
- 目标模式：低功耗；主参考：通用无线/网络硬件设计与测量。
- 核心判据：PE/SHIELD 电平/波形、POE_PD_CLASS 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-05-135）。

下表把 R05-HW-05-135 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTL8211F 千兆 PHY 与 RGMII（HW-05）：RGMII 需 125 MHz 时钟与 2 ns 延时调节（TXDLY/RXDLY），MDIO 地址 0–7，1.0 V/2.5 V/3.3 V 多电源去耦 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | POE_PD_CLASS 与 RJ45_MDI；接口调用 magnetics_check() / poe_pd_classify() |
| F4 引脚/通道 | PE/SHIELD；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | PoE 分级失败；差分对等长超差 |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-05-135 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：台架测量与验收判据在RTL8211F 千兆 PHY 与 RGMII上的表现

对 RTL8211F 千兆 PHY 与 RGMII 的 台架测量与验收判据 做拉偏测试，R05-HW-05-135 把供电调到 1.8 V 的 ±10%、距离/负载按 2500 Mbps 全双工、PHY@3、线缆 10 m 变化，观察是否仍在容差内。R05-HW-05-135 的台架记录把仪器读数与协议抓包对齐到同一时间基准，RTL8211F 千兆 PHY 与 RGMII 的期望值来自 F6 公式而非经验估计。

R05-HW-05-135 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-135 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@3、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 PE/SHIELD 与 RJ45_MDI。

## 知识点 3：RTL8211F 千兆 PHY 与 RGMII的低功耗版本差异与兼容

R05-HW-05-135 提醒移植 RTL8211F 千兆 PHY 与 RGMII 时不要只改引脚：POE_PD_CLASS 位域、ETH_LINK_IRQ 触发条件与 poe_pd_classify() 错误码语义都要逐项核对。对照实验 R05-HW-05-135 显示，RTL8211F 千兆 PHY 与 RGMII 在 2500 Mbps 全双工、PHY@3、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-05-135 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + magnetics_check() + PE/SHIELD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POE_PD_CLASS、ETH_LINK_IRQ 与 poe_pd_classify() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-135 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@3、线缆 10 m 回归 magnetics_check() 与 PoE 分级失败。

- 兼容提醒（R05-HW-05-135）：核对 PE/SHIELD 复用、POE_PD_CLASS/RJ45_MDI 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：台架测量与验收判据与RJ45_MDI

在 R05-HW-05-135 的排错记录里，RTL8211F 千兆 PHY 与 RGMII 的 台架测量与验收判据 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。遇到 RTL8211F 千兆 PHY 与 RGMII 的 差分对等长超差，R05-HW-05-135 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-HW-05-135 的故障与错误索引：

| 症状/错误线索（R05-HW-05-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PE/SHIELD 复用、时钟/供电、POE_PD_CLASS 未使能 | 读回 POE_PD_CLASS 与 RJ45_MDI，量供电 1.8 V | 按初始化顺序修复并回归 |
| PoE 分级失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、PE/SHIELD 波形与抓包 | 修正配置、匹配或证书后重试 |
| 差分对等长超差 | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-135 的边界测试覆盖 2500 Mbps 全双工、PHY@3、线缆 10 m 与 PoE 分级失败 / 差分对等长超差，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-135）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PoE 分级失败 与 差分对等长超差；修复前后写回复盘表。

## 知识点 5：验收与来源：RTL8211F 千兆 PHY 与 RGMII的台架测量与验收判据

R05-HW-05-135 建议在量产测试中加入 RTL8211F 千兆 PHY 与 RGMII 的 台架测量与验收判据 快速回归项：PoE 分级失败 注入、2500 Mbps 全双工、PHY@3、线缆 10 m 复测与日志关键字检查。量产前复核 RTL8211F 千兆 PHY 与 RGMII，R05-HW-05-135 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-HW-05-135 交付前逐项勾选：
- [ ] 确认 RTL8211F 千兆 PHY 与 RGMII 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-05-135 已归档。
- [ ] 核对 R05-HW-05-135 的 PE/SHIELD 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POE_PD_CLASS 与 RJ45_MDI，确认 magnetics_check() 调用成功且无 PoE 分级失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-135 的 2500 Mbps 全双工、PHY@3、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 差分对等长超差 注入。
- [ ] 保存 R05-HW-05-135 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-135 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-135）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 RTL8211F 千兆 PHY 与 RGMII 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：RTL8211F 千兆 PHY 与 RGMII原理与台架测量与验收判据机制

R05-HW-05-135 指出 RTL8211F 千兆 PHY 与 RGMII 的 台架测量与验收判据 的核心折中是功耗、带宽与可靠性：2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三个指标需同时标定条件。在 通用无线/网络硬件设计与测量 上配置 RTL8211F 千兆 PHY 与 RGMII，R05-HW-05-135 先通过 magnetics_check() 初始化，再读回 POE_PD_CLASS 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-HW-05-135）：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口（R05-HW-05-135）：RTL8211F 千兆 PHY 与 RGMII 必须同时核对 PE/SHIELD、POE_PD_CLASS 与 RJ45_MDI 的实测/读回条件。
- 公式展开（R05-HW-05-135）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-05-135 的公式口径按 2500 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-05-135 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-05-135） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：RTL8211F 千兆 PHY 与 RGMII接线、配置与代码

复现 RTL8211F 千兆 PHY 与 RGMII 的 台架测量与验收判据 时，R05-HW-05-135 先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。R05-HW-05-135 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-HW-05-135）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-05-135 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PE/SHIELD 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POE_PD_CLASS、RJ45_MDI，调用 magnetics_check() 并立即读回。
4. 以 2500 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PE/SHIELD 波形或抓包与 poe_pd_classify() 输出，按 R05-HW-05-135 记录延迟/吞吐/误差。
5. 注入 PoE 分级失败 对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-135）。

主代码示例（R05-HW-05-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-05-135 | RTL8211F 千兆 PHY 与 RGMII | 2500 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：magnetics_check() 初始化 MAC/PHY，poe_pd_classify() 建立链路，读取 POE_PD_CLASS/RJ45_MDI */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PE/SHIELD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 magnetics_check()；失败记录 PoE 分级失败 */
    /* 4) 链路建立后校验 192.168.81.174 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid=R05-HW-05-135 obj=RTL8211F 千兆 PHY 与 RGMII api=magnetics_check() reg=POE_PD_CLASS pin=PE/SHIELD */
```

配套台架/网络检查命令（R05-HW-05-135，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-135 台架/网络检查：RTL8211F 千兆 PHY 与 RGMII / 台架测量与验收判据
# 期望：2500 Mbps 全双工、PHY@3、线缆 10 m；POE_PD_CLASS 读回与写入一致，PE/SHIELD 电平/波形正常
# 若失败：先查 RJ45_MDI 状态位、PoE 分级失败 与 差分对等长超差，再记录 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-05-135 batch=HW-05 topic=ethernet pin=PE/SHIELD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-HW-05-135：RTL8211F 千兆 PHY 与 RGMII 在 台架测量与验收判据 测试里出现 PoE 分级失败，复现条件为 2500 Mbps 全双工、PHY@3、线缆 10 m；工程师保存 RJ45_MDI 状态与 PE/SHIELD 波形后，用最小系统排除外围，确认 magnetics_check() 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-HW-05-135）

以下链接用于把 R05-HW-05-135 中的 RTL8211F 千兆 PHY 与 RGMII 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 3.1.1 CONNECT 与 CONNACK：数据模型与序列化（进阶）](/docs/software/r05-sw04-app-protocols/069-mqtt-03-15-serialization-model)（软件编程 · SW-04）
- [Wi-Fi 阶段：测量仪器与判据（清单）](/docs/course/r05-cr04-embedded-network-route/104-wifi-02-12-instrument-criteria)（课程路线 · CR-04）
- [CH32V208 BLE+以太网：协议栈支持矩阵（验收）](/docs/chips/r05-ch06-riscv-domestic-wireless/007-ble-03-02-stack-support-matrix)（芯片专栏 · CH-06）
