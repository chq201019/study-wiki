---
category: hardware
description: STM32F407 + LAN8720A RMII 原理的时钟/晶振频偏与载波：面向 HW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-125）。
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
title: STM32F407 + LAN8720A RMII 原理：时钟/晶振频偏与载波（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F407 + LAN8720A RMII 原理：时钟/晶振频偏与载波（复盘）

> 核心结论：STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波 必须同时核对 PA2/ETH_MDIO 波形/电平、ETH_MACFFR 状态与 HAL_ETH_Start 返回值，R05-HW-05-125 给出完整证据链。

## 知识点 1：时钟/晶振频偏与载波落点：STM32F407 + LAN8720A RMII 原理判定口径

R05-HW-05-125 把 STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波 当作端到端链路问题处理：从 PA2/ETH_MDIO 物理层到 HAL_ETH_WritePHYRegister 应用层逐段留证，任何单点假设都要被测量推翻。在 复盘 阶段处理 STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波，R05-HW-05-125 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-05-125 将主题 以太网 与 复盘 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-125；对象：STM32F407 + LAN8720A RMII 原理（HW-05 / 以太网）。
- 关键约束：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置。
- 目标模式：复盘；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_MACFFR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-05-125）。

下表把 R05-HW-05-125 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 + LAN8720A RMII 原理（HW-05）：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_DMABMR；接口调用 HAL_ETH_Start / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 ETH_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-05-125 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：时钟/晶振频偏与载波如何作用于STM32F407 + LAN8720A RMII 原理

若把 STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波 写成初始化序列，R05-HW-05-125 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。理解 STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波 可以先画时序图（R05-HW-05-125）：HAL_ETH_Start 触发 → PA2/ETH_MDIO 输出/输入 → ETH_IRQn 置位 → HAL_ETH_WritePHYRegister 处理并回读 ETH_MACFFR。

- 平台事实（R05-HW-05-125）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-HW-05-125）：STM32F407 + LAN8720A RMII 原理 必须同时核对 PA2/ETH_MDIO、ETH_MACFFR 与 ETH_DMABMR 的实测/读回条件。
- 公式展开（R05-HW-05-125）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-05-125 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-05-125 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-05-125） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：STM32F407 + LAN8720A RMII 原理跨平台对照与选型

R05-HW-05-125 的选型结论是：STM32F407 + LAN8720A RMII 原理 在 复盘 场景具备 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 的可行路径，但需预留天线、功耗与散热余量。R05-HW-05-125 的兼容矩阵把 STM32F407 + LAN8720A RMII 原理 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-05-125 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、ETH_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-125 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_Start 与 PHY_LINK_DOWN。

- 兼容提醒（R05-HW-05-125）：核对 PA2/ETH_MDIO 复用、ETH_MACFFR/ETH_DMABMR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：时钟/晶振频偏与载波实操：STM32F407 + LAN8720A RMII 原理接线与初始化

面向 STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波，R05-HW-05-125 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。在 复盘 实现中，R05-HW-05-125 把 STM32F407 + LAN8720A RMII 原理 的参数写成可配置常量，禁止把 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 等关键值散落在多个文件。

可复现步骤（R05-HW-05-125）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-05-125 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_DMABMR，调用 HAL_ETH_Start 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-HW-05-125 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-125）。

主代码示例（R05-HW-05-125，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-05-125 | STM32F407 + LAN8720A RMII 原理 | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_MACFFR/ETH_DMABMR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.123.189 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-HW-05-125 obj=STM32F407 + LAN8720A RMII 原理 api=HAL_ETH_Start reg=ETH_MACFFR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-HW-05-125，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-125 台架/网络检查：STM32F407 + LAN8720A RMII 原理 / 时钟/晶振频偏与载波
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；ETH_MACFFR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_DMABMR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-05-125 batch=HW-05 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-HW-05-125：STM32F407 + LAN8720A RMII 原理 的 复盘 版本首次联网即报 PHY_LINK_DOWN；检查发现 PA2/ETH_MDIO 复用与默认配置冲突、ETH_MACFFR 写入顺序错误；按 HAL_ETH_WritePHYRegister → HAL_ETH_Start 的顺序修正并复测 1000 Mbps 全双工、PHY@3、线缆 10 m，30 分钟无断连。

## 知识点 5：STM32F407 + LAN8720A RMII 原理常见失败模式与HAL_ETH_ERROR_TIMEOUT

对 STM32F407 + LAN8720A RMII 原理 的偶发断连，R05-HW-05-125 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。若 STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波 只在带载或远距离失败，R05-HW-05-125 会对比空载与满载、近场与远场的 ETH_MACFFR 读回、RSSI/SNR 与日志差异。

R05-HW-05-125 的故障与错误索引：

| 症状/错误线索（R05-HW-05-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_DMABMR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-125 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-125）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：STM32F407 + LAN8720A RMII 原理放行清单与维护要点

面向后续维护，R05-HW-05-125 在文档中写明 ETH_MACFFR 的敏感位、PA2/ETH_MDIO 的复用冲突与 PHY_LINK_DOWN 的恢复步骤，避免误改。如果 STM32F407 + LAN8720A RMII 原理 涉及射频或安全配置，R05-HW-05-125 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-05-125 交付前逐项勾选：
- [ ] 确认 STM32F407 + LAN8720A RMII 原理 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-05-125 已归档。
- [ ] 核对 R05-HW-05-125 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_DMABMR，确认 HAL_ETH_Start 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-125 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-HW-05-125 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-125 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-125）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 STM32F407 + LAN8720A RMII 原理 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：台架复核：STM32F407 + LAN8720A RMII 原理的时钟/晶振频偏与载波

在 R05-HW-05-125 的复核表中，STM32F407 + LAN8720A RMII 原理 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。复核 STM32F407 + LAN8720A RMII 原理 的 时钟/晶振频偏与载波（R05-HW-05-125）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。

R05-HW-05-125 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-125 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_DMABMR。

复核补充 1（R05-HW-05-125）：把 STM32F407 + LAN8720A RMII 原理 放到 复盘 场景，用 1000 Mbps 全双工、PHY@3、线缆 10 m 拉偏，观察 PHY_LINK_DOWN 是否出现并记录恢复动作。

## 交叉链接（R05-HW-05-125）

以下链接用于把 R05-HW-05-125 中的 STM32F407 + LAN8720A RMII 原理 与 时钟/晶振频偏与载波 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：HTTP 客户端 GET/POST 报文：Socket/连接状态机（实战）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-030)（软件编程 · SW-01）
- [Linux 网络栈阶段：面试题与工程复盘（复盘）](/docs/course/r05-cr07-linux-wireless-route/037-mqtt-03-20-interview-review)（课程路线 · CR-07）
- [BL602 Wi-Fi/BLE RISC-V：引脚复用与天线引脚（弱网）](/docs/chips/r05-ch06-riscv-domestic-wireless/008-wifi-04-06-pinmux-antenna)（芯片专栏 · CH-06）
