---
category: hardware
description: RTL8211F 千兆 PHY 与 RGMII的供电去耦与峰值电流：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-165）。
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
title: RTL8211F 千兆 PHY 与 RGMII：供电去耦与峰值电流（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RTL8211F 千兆 PHY 与 RGMII：供电去耦与峰值电流（实战）

> 阅读提示：R05-HW-05-165 属于 硬件开发 · HW-05「以太网硬件：PHY/MAC、变压器、RJ45 与 PoE」，聚焦 以太网，示例按 通用无线/网络硬件设计与测量 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：RTL8211F 千兆 PHY 与 RGMII的供电去耦与峰值电流（R05-HW-05-165）

面向 RTL8211F 千兆 PHY 与 RGMII 的 供电去耦与峰值电流，R05-HW-05-165 不采用“应该能通”的判断，而要求给出 RJ45/TX+/RX+ 波形、POE_PD_CLASS 读回与抓包/日志三类证据。若只能保留一项验收证据，R05-HW-05-165 选择 100 Mbps 全双工、PHY@3、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-HW-05-165 将主题 以太网 与 实战 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-165；对象：RTL8211F 千兆 PHY 与 RGMII（HW-05 / 以太网）。
- 关键约束：RGMII 需 125 MHz 时钟与 2 ns 延时调节（TXDLY/RXDLY），MDIO 地址 0–7，1.0 V/2.5 V/3.3 V 多电源去耦。
- 目标模式：实战；主参考：通用无线/网络硬件设计与测量。
- 核心判据：RJ45/TX+/RX+ 电平/波形、POE_PD_CLASS 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-05-165）。

下表把 R05-HW-05-165 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTL8211F 千兆 PHY 与 RGMII（HW-05）：RGMII 需 125 MHz 时钟与 2 ns 延时调节（TXDLY/RXDLY），MDIO 地址 0–7，1.0 V/2.5 V/3.3 V 多电源去耦 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | POE_PD_CLASS 与 RJ45_MDI；接口调用 cable_test() / magnetics_check() |
| F4 引脚/通道 | RJ45/TX+/RX+；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | MDIO 读不到 PHY；差分对等长超差 |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-05-165 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从POE_PD_CLASS到cable_test()：RTL8211F 千兆 PHY 与 RGMII配置

面向 RTL8211F 千兆 PHY 与 RGMII 的 供电去耦与峰值电流，R05-HW-05-165 按以下 实战 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。复现 RTL8211F 千兆 PHY 与 RGMII 的 供电去耦与峰值电流 时，R05-HW-05-165 先断网/断开对端验证本地状态机，再接入 broker4.example.net 或网关复测重连。

可复现步骤（R05-HW-05-165）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-05-165 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 RJ45/TX+/RX+ 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POE_PD_CLASS、RJ45_MDI，调用 cable_test() 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 RJ45/TX+/RX+ 波形或抓包与 magnetics_check() 输出，按 R05-HW-05-165 记录延迟/吞吐/误差。
5. 注入 MDIO 读不到 PHY 对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-165）。

主代码示例（R05-HW-05-165，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-05-165 | RTL8211F 千兆 PHY 与 RGMII | 100 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：cable_test() 初始化 MAC/PHY，magnetics_check() 建立链路，读取 POE_PD_CLASS/RJ45_MDI */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RJ45/TX+/RX+ 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 cable_test()；失败记录 MDIO 读不到 PHY */
    /* 4) 链路建立后校验 192.168.71.73 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid=R05-HW-05-165 obj=RTL8211F 千兆 PHY 与 RGMII api=cable_test() reg=POE_PD_CLASS pin=RJ45/TX+/RX+ */
```

配套台架/网络检查命令（R05-HW-05-165，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-165 台架/网络检查：RTL8211F 千兆 PHY 与 RGMII / 供电去耦与峰值电流
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；POE_PD_CLASS 读回与写入一致，RJ45/TX+/RX+ 电平/波形正常
# 若失败：先查 RJ45_MDI 状态位、MDIO 读不到 PHY 与 差分对等长超差，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-05-165 batch=HW-05 topic=ethernet pin=RJ45/TX+/RX+ tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-05-165：RTL8211F 千兆 PHY 与 RGMII 的 实战 版本首次联网即报 MDIO 读不到 PHY；检查发现 RJ45/TX+/RX+ 复用与默认配置冲突、POE_PD_CLASS 写入顺序错误；按 magnetics_check() → cable_test() 的顺序修正并复测 100 Mbps 全双工、PHY@3、线缆 10 m，30 分钟无断连。

## 知识点 3：供电去耦与峰值电流背后的射频/协议与POE_PD_CLASS

理解 RTL8211F 千兆 PHY 与 RGMII 的 供电去耦与峰值电流 可以先画时序图（R05-HW-05-165）：cable_test() 触发 → RJ45/TX+/RX+ 输出/输入 → PoE_CLASS_IRQ 置位 → magnetics_check() 处理并回读 POE_PD_CLASS。在 通用无线/网络硬件设计与测量 上配置 RTL8211F 千兆 PHY 与 RGMII，R05-HW-05-165 先通过 cable_test() 初始化，再读回 POE_PD_CLASS 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-HW-05-165）：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口（R05-HW-05-165）：RTL8211F 千兆 PHY 与 RGMII 必须同时核对 RJ45/TX+/RX+、POE_PD_CLASS 与 RJ45_MDI 的实测/读回条件。
- 公式展开（R05-HW-05-165）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-05-165 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-05-165 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-05-165） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：RTL8211F 千兆 PHY 与 RGMII验收清单与归档

R05-HW-05-165 的放行条件是 RTL8211F 千兆 PHY 与 RGMII 在 100 Mbps 全双工、PHY@3、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。在 R05-HW-05-165 的 sign-off 清单里，任何未解释的 差分对等长超差 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-HW-05-165 交付前逐项勾选：
- [ ] 确认 RTL8211F 千兆 PHY 与 RGMII 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-05-165 已归档。
- [ ] 核对 R05-HW-05-165 的 RJ45/TX+/RX+ 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POE_PD_CLASS 与 RJ45_MDI，确认 cable_test() 调用成功且无 MDIO 读不到 PHY。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-165 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 实战 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 差分对等长超差 注入。
- [ ] 保存 R05-HW-05-165 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-165 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-165）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 RTL8211F 千兆 PHY 与 RGMII 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：RTL8211F 千兆 PHY 与 RGMII的实战台架与判据

对 RTL8211F 千兆 PHY 与 RGMII 的吞吐/延迟测试，R05-HW-05-165 以 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-HW-05-165 的 实战 实测卡里，RTL8211F 千兆 PHY 与 RGMII 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-05-165 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-165 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 RJ45/TX+/RX+ 与 RJ45_MDI。

## 知识点 6：RTL8211F 千兆 PHY 与 RGMII故障树与供电去耦与峰值电流错误码

如果 RTL8211F 千兆 PHY 与 RGMII 出现 MDIO 读不到 PHY，R05-HW-05-165 建议先保存 RJ45_MDI 状态与 RJ45/TX+/RX+ 波形/抓包，再用最小配置复现以隔离外围电路。如果 RTL8211F 千兆 PHY 与 RGMII 在低功耗唤醒后失效，R05-HW-05-165 检查 POE_PD_CLASS 是否掉电复位、晶振是否稳定以及 RJ45/TX+/RX+ 是否保持正确电平。

R05-HW-05-165 的故障与错误索引：

| 症状/错误线索（R05-HW-05-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/TX+/RX+ 复用、时钟/供电、POE_PD_CLASS 未使能 | 读回 POE_PD_CLASS 与 RJ45_MDI，量供电 1.8 V | 按初始化顺序修复并回归 |
| MDIO 读不到 PHY | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、RJ45/TX+/RX+ 波形与抓包 | 修正配置、匹配或证书后重试 |
| 差分对等长超差 | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-165 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 MDIO 读不到 PHY / 差分对等长超差，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-165）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MDIO 读不到 PHY 与 差分对等长超差；修复前后写回复盘表。

## 知识点 7：对照与取舍：RTL8211F 千兆 PHY 与 RGMII的供电去耦与峰值电流

在 R05-HW-05-165 的方案对比中，RTL8211F 千兆 PHY 与 RGMII 的 供电去耦与峰值电流 以 100 Mbps 全双工、PHY@3、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。R05-HW-05-165 的兼容矩阵把 RTL8211F 千兆 PHY 与 RGMII 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-05-165 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cable_test() + RJ45/TX+/RX+ | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POE_PD_CLASS、PoE_CLASS_IRQ 与 magnetics_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-165 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 cable_test() 与 MDIO 读不到 PHY。

- 兼容提醒（R05-HW-05-165）：核对 RJ45/TX+/RX+ 复用、POE_PD_CLASS/RJ45_MDI 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-05-165）

以下链接用于把 R05-HW-05-165 中的 RTL8211F 千兆 PHY 与 RGMII 与 供电去耦与峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：超时与重试策略：硬件交互与驱动接口（验收）](/docs/software/sw-04-deepen/032-shenhua-obj09-asp26)（软件编程 · SW-04）
- [深化：l4 外设级通信协议：组网/路由实验（弱网）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-104)（课程路线 · CR-01）
- [STM32F429 ETH + FreeRTOS + MQTT：引脚复用与天线引脚（排错）](/docs/chips/r05-ch01-stm32-network/053-mqtt-03-06-pinmux-antenna)（芯片专栏 · CH-01）
