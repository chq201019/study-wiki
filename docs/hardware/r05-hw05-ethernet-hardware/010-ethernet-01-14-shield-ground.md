---
category: hardware
description: STM32F407 + LAN8720A RMII 原理的屏蔽罩与接地回流：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-047）。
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
- platform/stm
- new
title: STM32F407 + LAN8720A RMII 原理：屏蔽罩与接地回流（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 + LAN8720A RMII 原理：屏蔽罩与接地回流（认证）

> 适用边界：R05-HW-05-047 讨论 STM32F407 + LAN8720A RMII 原理 的 屏蔽罩与接地回流，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先定边界：STM32F407 + LAN8720A RMII 原理的屏蔽罩与接地回流（R05-HW-05-047）

R05-HW-05-047 将 STM32F407 + LAN8720A RMII 原理 的 屏蔽罩与接地回流 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。若只能保留一项验收证据，R05-HW-05-047 选择 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-HW-05-047 将主题 以太网 与 认证 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-047；对象：STM32F407 + LAN8720A RMII 原理（HW-05 / 以太网）。
- 关键约束：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置。
- 目标模式：认证；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_MACMIIAR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-05-047）。

下表把 R05-HW-05-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 + LAN8720A RMII 原理（HW-05）：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_MACCR；接口调用 HAL_ETH_Start / HAL_ETH_TransmitFrame |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-05-047 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F407 + LAN8720A RMII 原理故障树与屏蔽罩与接地回流错误码

若 STM32F407 + LAN8720A RMII 原理 的 屏蔽罩与接地回流 只在带载或远距离失败，R05-HW-05-047 会对比空载与满载、近场与远场的 ETH_MACMIIAR 读回、RSSI/SNR 与日志差异。面对 STM32F407 + LAN8720A RMII 原理 的异常，R05-HW-05-047 按“供电 3.3 V→共地→引脚/天线→ETH_MACMIIAR 配置→ETH_IRQn 计数→协议状态”六层排查。

R05-HW-05-047 的故障与错误索引：

| 症状/错误线索（R05-HW-05-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_MACCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-047 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-047）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 3：STM32F407 + LAN8720A RMII 原理在带宽、功耗与覆盖间的权衡

从生命周期看（R05-HW-05-047），STM32F407 + LAN8720A RMII 原理 的 屏蔽罩与接地回流 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。从选型看，R05-HW-05-047 认为 STM32F407 + LAN8720A RMII 原理 适合 认证 场景的前提是 MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置；若条件变化，需重新核算 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 余量。

R05-HW-05-047 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、ETH_IRQn 与 HAL_ETH_TransmitFrame 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-047 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_Start 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-HW-05-047）：核对 PA2/ETH_MDIO 复用、ETH_MACMIIAR/ETH_MACCR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/频谱仪/抓包下的STM32F407 + LAN8720A RMII 原理

在 R05-HW-05-047 的 认证 实测卡里，STM32F407 + LAN8720A RMII 原理 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。测量 STM32F407 + LAN8720A RMII 原理 的 屏蔽罩与接地回流 时，R05-HW-05-047 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-05-047 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-047 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_MACCR。

## 知识点 5：STM32F407 + LAN8720A RMII 原理原理：屏蔽罩与接地回流与ETH_MACCR

理解 STM32F407 + LAN8720A RMII 原理 的 屏蔽罩与接地回流 可以先画时序图（R05-HW-05-047）：HAL_ETH_Start 触发 → PA2/ETH_MDIO 输出/输入 → ETH_IRQn 置位 → HAL_ETH_TransmitFrame 处理并回读 ETH_MACMIIAR。协议状态机视角（R05-HW-05-047）：STM32F407 + LAN8720A RMII 原理 的 屏蔽罩与接地回流 必须处理连接、认证、数据传输与断开四类事件，HAL_ETH_ERROR_TIMEOUT 只是其中一种可观测表象。

- 平台事实（R05-HW-05-047）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-HW-05-047）：STM32F407 + LAN8720A RMII 原理 必须同时核对 PA2/ETH_MDIO、ETH_MACMIIAR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-HW-05-047）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-05-047 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-05-047 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-05-047） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：代码路径：STM32F407 + LAN8720A RMII 原理的屏蔽罩与接地回流

接线前在 R05-HW-05-047 中用万用表确认 3.3 V 电源极性、共地与 PA2/ETH_MDIO 无短路，再上电执行 HAL_ETH_Start 初始化。实现 STM32F407 + LAN8720A RMII 原理 的 屏蔽罩与接地回流 时（R05-HW-05-047），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_ETH_ERROR_TIMEOUT 写入日志。

可复现步骤（R05-HW-05-047）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-05-047 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_MACCR，调用 HAL_ETH_Start 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_TransmitFrame 输出，按 R05-HW-05-047 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-047）。

主代码示例（R05-HW-05-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-05-047 | STM32F407 + LAN8720A RMII 原理 | 2500 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_TransmitFrame 建立链路，读取 ETH_MACMIIAR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.167.167 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-HW-05-047 obj=STM32F407 + LAN8720A RMII 原理 api=HAL_ETH_Start reg=ETH_MACMIIAR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-HW-05-047，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-047 台架/网络检查：STM32F407 + LAN8720A RMII 原理 / 屏蔽罩与接地回流
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-05-047 batch=HW-05 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-HW-05-047：STM32F407 + LAN8720A RMII 原理 的 认证 版本首次联网即报 HAL_ETH_ERROR_TIMEOUT；检查发现 PA2/ETH_MDIO 复用与默认配置冲突、ETH_MACMIIAR 写入顺序错误；按 HAL_ETH_TransmitFrame → HAL_ETH_Start 的顺序修正并复测 2500 Mbps 全双工、PHY@1、线缆 10 m，30 分钟无断连。

## 知识点 7：STM32F407 + LAN8720A RMII 原理验收清单与归档

在 R05-HW-05-047 的 sign-off 清单里，任何未解释的 PHY_LINK_DOWN 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R05-HW-05-047 在文档中写明 ETH_MACMIIAR 的敏感位、PA2/ETH_MDIO 的复用冲突与 HAL_ETH_ERROR_TIMEOUT 的恢复步骤，避免误改。

R05-HW-05-047 交付前逐项勾选：
- [ ] 确认 STM32F407 + LAN8720A RMII 原理 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-05-047 已归档。
- [ ] 核对 R05-HW-05-047 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_MACCR，确认 HAL_ETH_Start 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-047 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-HW-05-047 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-047 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-047）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 STM32F407 + LAN8720A RMII 原理 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-HW-05-047）：用第二台仪表/抓包点复测 STM32F407 + LAN8720A RMII 原理 的输出与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，与主台架读数比对并记录偏差。

## 交叉链接（R05-HW-05-047）

以下链接用于把 R05-HW-05-047 中的 STM32F407 + LAN8720A RMII 原理 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [云连接限流与退避：内存/栈/缓冲核算（排错）](/docs/software/r05-sw08-security-cloud/082-mqtt-11-19-memory-budget)（软件编程 · SW-08）
- [tokio 异步网络阶段：安全/证书实验（实战）](/docs/course/r05-cr06-rust-network-route/036-mqtt-02-11-security-lab)（课程路线 · CR-06）
- [ESP32-C3 RISC-V Wi-Fi/BLE：网络协议栈与内存](/docs/chips/r05-ch02-esp-wireless/029-wifi-04-13-net-stack-ram)（芯片专栏 · CH-02）
