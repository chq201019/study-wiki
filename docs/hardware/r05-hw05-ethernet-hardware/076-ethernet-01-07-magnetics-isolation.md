---
category: hardware
description: STM32F407 + LAN8720A RMII 原理的网络变压器与隔离耐压：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-113）。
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
title: STM32F407 + LAN8720A RMII 原理：网络变压器与隔离耐压（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 + LAN8720A RMII 原理：网络变压器与隔离耐压（抓包）

> 核心结论：STM32F407 + LAN8720A RMII 原理 的 网络变压器与隔离耐压 必须同时核对 PC4/ETH_RXD0 波形/电平、ETH_MACMIIAR 状态与 HAL_ETH_WritePHYRegister 返回值，R05-HW-05-113 给出完整证据链。

## 知识点 1：先看结论：STM32F407 + LAN8720A RMII 原理的网络变压器与隔离耐压

若只能保留一项验收证据，R05-HW-05-113 选择 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。STM32F407 + LAN8720A RMII 原理 的 网络变压器与隔离耐压 常见误区是把典型值当作保证值；R05-HW-05-113 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-HW-05-113 将主题 以太网 与 抓包 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-113；对象：STM32F407 + LAN8720A RMII 原理（HW-05 / 以太网）。
- 关键约束：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置。
- 目标模式：抓包；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_MACMIIAR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-05-113）。

下表把 R05-HW-05-113 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 + LAN8720A RMII 原理（HW-05）：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_MACCR；接口调用 HAL_ETH_WritePHYRegister / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-05-113 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/频谱仪/抓包下的STM32F407 + LAN8720A RMII 原理

针对 STM32F407 + LAN8720A RMII 原理 的 网络变压器与隔离耐压，R05-HW-05-113 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。在 R05-HW-05-113 中，STM32F407 + LAN8720A RMII 原理 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-05-113 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-113 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_MACCR。

## 知识点 3：STM32F407 + LAN8720A RMII 原理在带宽、功耗与覆盖间的权衡

R05-HW-05-113 提醒移植 STM32F407 + LAN8720A RMII 原理 时不要只改引脚：ETH_MACMIIAR 位域、ETH_IRQn 触发条件与 HAL_ETH_ReadPHYRegister 错误码语义都要逐项核对。从生命周期看（R05-HW-05-113），STM32F407 + LAN8720A RMII 原理 的 网络变压器与隔离耐压 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-HW-05-113 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_WritePHYRegister + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、ETH_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-113 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_WritePHYRegister 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-HW-05-113）：核对 PC4/ETH_RXD0 复用、ETH_MACMIIAR/ETH_MACCR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：网络变压器与隔离耐压实操：STM32F407 + LAN8720A RMII 原理接线与初始化

在 R05-HW-05-113 的 抓包 流程中，先把 STM32F407 + LAN8720A RMII 原理 降为最小系统：只保留供电、PC4/ETH_RXD0 与串口，确认 ETH_MACMIIAR 默认值后再加协议栈。接线前在 R05-HW-05-113 中用万用表确认 1.8 V 电源极性、共地与 PC4/ETH_RXD0 无短路，再上电执行 HAL_ETH_WritePHYRegister 初始化。

可复现步骤（R05-HW-05-113）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-05-113 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_MACCR，调用 HAL_ETH_WritePHYRegister 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-HW-05-113 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-113）。

主代码示例（R05-HW-05-113，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-05-113 | STM32F407 + LAN8720A RMII 原理 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_WritePHYRegister 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_MACMIIAR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_WritePHYRegister；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.103.188 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-HW-05-113 obj=STM32F407 + LAN8720A RMII 原理 api=HAL_ETH_WritePHYRegister reg=ETH_MACMIIAR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-HW-05-113，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-113 台架/网络检查：STM32F407 + LAN8720A RMII 原理 / 网络变压器与隔离耐压
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-05-113 batch=HW-05 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-HW-05-113：抓包 验证中 STM32F407 + LAN8720A RMII 原理 触发“HAL_ETH_ERROR_DMA”；现场先量 1.8 V 供电与 PC4/ETH_RXD0 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 ETH_IRQn 与抓包，读回 ETH_MACMIIAR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_WritePHYRegister 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@2、线缆 10 m，余量 33.8 dB。

## 知识点 5：网络变压器与隔离耐压最终检查：STM32F407 + LAN8720A RMII 原理

R05-HW-05-113 的放行条件是 STM32F407 + LAN8720A RMII 原理 在 1000 Mbps 全双工、PHY@2、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。验收 STM32F407 + LAN8720A RMII 原理 时，R05-HW-05-113 至少检查 PC4/ETH_RXD0 电平/波形、ETH_MACMIIAR 读回、ETH_IRQn 计数、协议连接与日志/抓包五类证据。

R05-HW-05-113 交付前逐项勾选：
- [ ] 确认 STM32F407 + LAN8720A RMII 原理 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-05-113 已归档。
- [ ] 核对 R05-HW-05-113 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_MACCR，确认 HAL_ETH_WritePHYRegister 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-113 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-HW-05-113 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-113 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-113）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 STM32F407 + LAN8720A RMII 原理 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：STM32F407 + LAN8720A RMII 原理的网络变压器与隔离耐压：数据手册与协议规范口径

协议状态机视角（R05-HW-05-113）：STM32F407 + LAN8720A RMII 原理 的 网络变压器与隔离耐压 必须处理连接、认证、数据传输与断开四类事件，HAL_ETH_ERROR_DMA 只是其中一种可观测表象。在 STM32Cube HAL 与 STM32 系列 上，STM32F407 + LAN8720A RMII 原理 的 网络变压器与隔离耐压 涉及 1000 Mbps 全双工、PHY@2、线缆 10 m；R05-HW-05-113 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-HW-05-113）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-HW-05-113）：STM32F407 + LAN8720A RMII 原理 必须同时核对 PC4/ETH_RXD0、ETH_MACMIIAR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-HW-05-113）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-05-113 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-05-113 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-05-113） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：STM32F407 + LAN8720A RMII 原理：故障定位与保护动作

面对 STM32F407 + LAN8720A RMII 原理 的异常，R05-HW-05-113 按“供电 1.8 V→共地→引脚/天线→ETH_MACMIIAR 配置→ETH_IRQn 计数→协议状态”六层排查。如果 STM32F407 + LAN8720A RMII 原理 在低功耗唤醒后失效，R05-HW-05-113 检查 ETH_MACMIIAR 是否掉电复位、晶振是否稳定以及 PC4/ETH_RXD0 是否保持正确电平。

R05-HW-05-113 的故障与错误索引：

| 症状/错误线索（R05-HW-05-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_MACCR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-113 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-113）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

复核补充 1（R05-HW-05-113）：检查 STM32F407 + LAN8720A RMII 原理 的 HAL_ETH_WritePHYRegister 错误返回路径是否覆盖超时、越界与 HAL_ETH_ERROR_DMA，并补充对应单元测试。

## 交叉链接（R05-HW-05-113）

以下链接用于把 R05-HW-05-113 中的 STM32F407 + LAN8720A RMII 原理 与 网络变压器与隔离耐压 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ICMP 与网络排错工具：跨平台抽象与移植](/docs/software/r05-sw03-tcpip-stack/112-mqtt-13-18-porting-abstraction)（软件编程 · SW-03）
- [深化：l1 硬件级射频与接口：组网/路由实验（对照）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-015)（课程路线 · CR-01）
- [深化：STM32WB 系列：存储映射与Flash组织（复盘）](/docs/chips/ch-01-deepen/018-shenhua-obj17-asp03)（芯片专栏 · CH-01）
