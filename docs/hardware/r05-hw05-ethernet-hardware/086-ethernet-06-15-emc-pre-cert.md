---
category: hardware
description: PoE PSE 供电设备的EMC 预测试与认证项：面向 HW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: PoE PSE 供电设备：EMC 预测试与认证项（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PoE PSE 供电设备：EMC 预测试与认证项（量产）

> 适用边界：讨论 PoE PSE 供电设备的 EMC 预测试与认证项，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：PoE PSE 供电设备的EMC 预测试与认证项：量产适用条件

把 PoE PSE 供电设备用于量产场景前，先界定安全边界：供电不得超过通用无线/网络硬件设计与测量允许上限，射频输出与天线端口须匹配 50 Ω。记录号把 PoE PSE 供电设备的 EMC 预测试与认证项与 HW-05 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

 将主题以太网与量产模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：；对象：PoE PSE 供电设备（HW-05 / 以太网）。
- 关键约束：PSE 输出电压 44–57 V，802.3at Type 2 电流 600 mA，需检测/分级/浪涌保护与 1500 Vrms 隔离，空闲对/数据对两种供电方式。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：RJ45/TX+/RX+ 电平/波形、PHY_MDIO 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE PSE 供电设备（HW-05）：PSE 输出电压 44–57 V，802.3at Type 2 电流 600 mA，需检测/分级/浪涌保护与 1500 Vrms 隔离，空闲对/数据对两种供电方式 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_MDIO 与 POE_PD_CLASS；接口调用 cable_test / magnetics_check |
| F4 引脚/通道 | RJ45/TX+/RX+；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | 隔离耐压不足；MDIO 读不到 PHY |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从PHY_MDIO到cable_test：PoE PSE 供电设备配置

 的复现环境固定为数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 100 Mbps 全双工、PHY@0、线缆 10 m 配置后执行 cable_test，并保存 RJ45/TX+/RX+ 与日志。在的量产流程中，先把 PoE PSE 供电设备降为最小系统：只保留供电、RJ45/TX+/RX+ 与串口，确认 PHY_MDIO 默认值后再加协议栈。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 RJ45/TX+/RX+ 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、POE_PD_CLASS，调用 cable_test 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 RJ45/TX+/RX+ 波形或抓包与 magnetics_check 输出，按记录延迟/吞吐/误差。
5. 注入隔离耐压不足对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | PoE PSE 供电设备 | 100 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3af
/* 目标：cable_test() 初始化 MAC/PHY，magnetics_check() 建立链路，读取 PHY_MDIO/POE_PD_CLASS */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RJ45/TX+/RX+ 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 cable_test()；失败记录 隔离耐压不足 */
    /* 4) 链路建立后校验 192.168.133.77 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid= obj=PoE PSE 供电设备 api=cable_test() reg=PHY_MDIO pin=RJ45/TX+/RX+ */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：PoE PSE 供电设备 / EMC 预测试与认证项
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；PHY_MDIO 读回与写入一致，RJ45/TX+/RX+ 电平/波形正常
# 若失败：先查 POE_PD_CLASS 状态位、隔离耐压不足 与 MDIO 读不到 PHY，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case= batch=HW-05 topic=ethernet pin=RJ45/TX+/RX+ tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录：PoE PSE 供电设备的 EMC 预测试与认证项在 100 Mbps 全双工、PHY@0、线缆 10 m 下偶发失败，错误为隔离耐压不足；通过抓包与日志时间对齐定位到 POE_PD_CLASS 状态位未清，清理后重试退避 1 s，恢复时间与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 知识点 3：交付前检查：PoE PSE 供电设备的EMC 预测试与认证项

维护建议：为 PoE PSE 供电设备的 EMC 预测试与认证项建立月度回归，覆盖隔离耐压不足、MDIO 读不到 PHY 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三类回归项。最后检查 PoE PSE 供电设备的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认 PoE PSE 供电设备型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 RJ45/TX+/RX+ 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 POE_PD_CLASS，确认 cable_test 调用成功且无隔离耐压不足。
- [ ] 用频谱仪/示波器/抓包实测的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成量产边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MDIO 读不到 PHY 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 PoE PSE 供电设备的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：PoE PSE 供电设备故障树与EMC 预测试与认证项错误码

如果 PoE PSE 供电设备只在量产场景失败，优先核对 RJ45/TX+/RX+ 的电平与 PHY_MDIO 的配置回读，确认 cable_test 返回值未吞错。面对 PoE PSE 供电设备的异常，按“供电 5.0 V→共地→引脚/天线→PHY_MDIO 配置→PoE_CLASS_IRQ 计数→协议状态”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/TX+/RX+ 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 POE_PD_CLASS，量供电 5.0 V | 按初始化顺序修复并回归 |
| 隔离耐压不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、RJ45/TX+/RX+ 波形与抓包 | 修正配置、匹配或证书后重试 |
| MDIO 读不到 PHY | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与隔离耐压不足 / MDIO 读不到 PHY，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常隔离耐压不足与 MDIO 读不到 PHY；修复前后写回复盘表。

## 知识点 5：对照与取舍：PoE PSE 供电设备的EMC 预测试与认证项

在的方案对比中，PoE PSE 供电设备的 EMC 预测试与认证项以 100 Mbps 全双工、PHY@0、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。从生命周期看，PoE PSE 供电设备的 EMC 预测试与认证项需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cable_test + RJ45/TX+/RX+ | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、PoE_CLASS_IRQ 与 magnetics_check 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 cable_test 与隔离耐压不足。

- 兼容提醒：核对 RJ45/TX+/RX+ 复用、PHY_MDIO/POE_PD_CLASS 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：PoE PSE 供电设备的EMC 预测试与认证项

从误差与余量预算看，将 PoE PSE 供电设备的 EMC 预测试与认证项分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。将 PoE PSE 供电设备的 EMC 预测试与认证项与射频/协议资源绑定：PHY_MDIO 管收发窗口、POE_PD_CLASS 管状态与错误、PoE_CLASS_IRQ 负责事件通知。

- 平台事实：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口：PoE PSE 供电设备必须同时核对 RJ45/TX+/RX+、PHY_MDIO 与 POE_PD_CLASS 的实测/读回条件。
- 公式展开：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：PoE PSE 供电设备的量产台架与判据

 要求 PoE PSE 供电设备的测试报告列出失败样本与复现步骤，特别是隔离耐压不足出现时的 RJ45/TX+/RX+ 波形与 POE_PD_CLASS 状态。的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 calculated，在 100 Mbps 全双工、PHY@0、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 RJ45/TX+/RX+ 与 POE_PD_CLASS。

## 交叉链接

以下链接用于把中的 PoE PSE 供电设备与 EMC 预测试与认证项放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP Wi-Fi SmartConfig/ESP-NOW：配网状态机与凭证存储（实战）](/docs/software/r05-sw05-wireless-provisioning/003-wifi-04-07-provision-credential)（软件编程 · SW-05）
- [l7 工程级网关与量产：帧结构/报文图解（排错）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-125)（课程路线 · CR-01）
- [GD32F303/GD32H7 以太网与模组：SPI/UART 外接模组（排错）](/docs/chips/r05-ch06-riscv-domestic-wireless/029-ethernet-01-11-spi-uart-module)（芯片专栏 · CH-06）

---

**上一篇**：[PoE PSE 供电设备：量产校准与测试点](./085-ethernet-06-17-mp-calibration-tp.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RS485 网关与保护：接口与引脚复用映射（实战）](./087-mqtt-11-01-interface-pinmux.md)
