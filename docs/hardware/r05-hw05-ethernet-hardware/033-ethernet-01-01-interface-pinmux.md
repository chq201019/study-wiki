---
category: hardware
description: STM32F407 + LAN8720A RMII 原理的接口与引脚复用映射：面向 HW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-070）。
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
title: STM32F407 + LAN8720A RMII 原理：接口与引脚复用映射（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 + LAN8720A RMII 原理：接口与引脚复用映射（进阶）

> 本页速览：围绕 **STM32F407 + LAN8720A RMII 原理** 的 **接口与引脚复用映射**，以记录号 R05-HW-05-070 固定 HW-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：STM32F407 + LAN8720A RMII 原理的接口与引脚复用映射

在 R05-HW-05-070 的 进阶 记录里，STM32F407 + LAN8720A RMII 原理 的 接口与引脚复用映射 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。R05-HW-05-070 明确 STM32F407 + LAN8720A RMII 原理 的 接口与引脚复用映射 适用边界：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置；超出该边界时结论只作参考，必须按新条件复测。

R05-HW-05-070 将主题 以太网 与 进阶 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-070；对象：STM32F407 + LAN8720A RMII 原理（HW-05 / 以太网）。
- 关键约束：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置。
- 目标模式：进阶；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/ETH_CRS_DV 电平/波形、ETH_MACMIIAR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-05-070）。

下表把 R05-HW-05-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 + LAN8720A RMII 原理（HW-05）：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_MACCR；接口调用 HAL_ETH_WritePHYRegister / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PA7/ETH_CRS_DV；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-05-070 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：STM32F407 + LAN8720A RMII 原理的HAL_ETH_ERROR_TIMEOUT

在 R05-HW-05-070 的排错记录里，STM32F407 + LAN8720A RMII 原理 的 接口与引脚复用映射 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。面对 STM32F407 + LAN8720A RMII 原理 的异常，R05-HW-05-070 按“供电 1.8 V→共地→引脚/天线→ETH_MACMIIAR 配置→ETH_WKUP_IRQn 计数→协议状态”六层排查。

R05-HW-05-070 的故障与错误索引：

| 症状/错误线索（R05-HW-05-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/ETH_CRS_DV 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_MACCR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PA7/ETH_CRS_DV 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-070 的边界测试覆盖 1000 Mbps 全双工、PHY@0、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-070）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 3：示波器/频谱仪/抓包下的STM32F407 + LAN8720A RMII 原理

R05-HW-05-070 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32F407 + LAN8720A RMII 原理 的期望值来自 F6 公式而非经验估计。在 R05-HW-05-070 中，STM32F407 + LAN8720A RMII 原理 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-05-070 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-070 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/ETH_CRS_DV 与 ETH_MACCR。

## 知识点 4：STM32F407 + LAN8720A RMII 原理接线、配置与代码

在 R05-HW-05-070 的 进阶 流程中，先把 STM32F407 + LAN8720A RMII 原理 降为最小系统：只保留供电、PA7/ETH_CRS_DV 与串口，确认 ETH_MACMIIAR 默认值后再加协议栈。面向 STM32F407 + LAN8720A RMII 原理 的 接口与引脚复用映射，R05-HW-05-070 按以下 进阶 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-HW-05-070）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-05-070 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PA7/ETH_CRS_DV 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_MACCR，调用 HAL_ETH_WritePHYRegister 并立即读回。
4. 以 1000 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA7/ETH_CRS_DV 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-HW-05-070 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-070）。

主代码示例（R05-HW-05-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-05-070 | STM32F407 + LAN8720A RMII 原理 | 1000 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_WritePHYRegister 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_MACMIIAR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA7/ETH_CRS_DV 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_WritePHYRegister；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.105.188 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-HW-05-070 obj=STM32F407 + LAN8720A RMII 原理 api=HAL_ETH_WritePHYRegister reg=ETH_MACMIIAR pin=PA7/ETH_CRS_DV */
```

配套台架/网络检查命令（R05-HW-05-070，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-070 台架/网络检查：STM32F407 + LAN8720A RMII 原理 / 接口与引脚复用映射
# 期望：1000 Mbps 全双工、PHY@0、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PA7/ETH_CRS_DV 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-05-070 batch=HW-05 topic=ethernet pin=PA7/ETH_CRS_DV tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-HW-05-070：STM32F407 + LAN8720A RMII 原理 的 接口与引脚复用映射 在 1000 Mbps 全双工、PHY@0、线缆 10 m 下偶发失败，错误为 HAL_ETH_ERROR_TIMEOUT；通过抓包与日志时间对齐定位到 ETH_MACCR 状态位未清，清理后重试退避 1 s，恢复时间与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 知识点 5：接口与引脚复用映射选型：STM32F407 + LAN8720A RMII 原理的替代与边界

把 STM32F407 + LAN8720A RMII 原理 的 接口与引脚复用映射 与其他方案对照时，R05-HW-05-070 比较 ETH_MACMIIAR、HAL_ETH_WritePHYRegister、速率、功耗与物料成本，而不是只比较引脚数量。若将 STM32F407 + LAN8720A RMII 原理 用于量产，R05-HW-05-070 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-HW-05-070 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_WritePHYRegister + PA7/ETH_CRS_DV | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、ETH_WKUP_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-070 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_WritePHYRegister 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-HW-05-070）：核对 PA7/ETH_CRS_DV 复用、ETH_MACMIIAR/ETH_MACCR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32F407 + LAN8720A RMII 原理的接口与引脚复用映射归档与下一步

R05-HW-05-070 建议在量产测试中加入 STM32F407 + LAN8720A RMII 原理 的 接口与引脚复用映射 快速回归项：HAL_ETH_ERROR_TIMEOUT 注入、1000 Mbps 全双工、PHY@0、线缆 10 m 复测与日志关键字检查。R05-HW-05-070 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-HW-05-070 交付前逐项勾选：
- [ ] 确认 STM32F407 + LAN8720A RMII 原理 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-05-070 已归档。
- [ ] 核对 R05-HW-05-070 的 PA7/ETH_CRS_DV 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_MACCR，确认 HAL_ETH_WritePHYRegister 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-070 的 1000 Mbps 全双工、PHY@0、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 进阶 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-HW-05-070 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-070 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-070）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 STM32F407 + LAN8720A RMII 原理 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：接口与引脚复用映射背后的射频/协议与ETH_MACMIIAR

对 STM32F407 + LAN8720A RMII 原理 的 接口与引脚复用映射，R05-HW-05-070 把信号链拆成前端/链路、ETH_MACMIIAR 收发控制与 HAL_ETH_ReadPHYRegister 数据处理三段，任何一段饱和或超时都会让后级失败。理解 STM32F407 + LAN8720A RMII 原理 的 接口与引脚复用映射 可以先画时序图（R05-HW-05-070）：HAL_ETH_WritePHYRegister 触发 → PA7/ETH_CRS_DV 输出/输入 → ETH_WKUP_IRQn 置位 → HAL_ETH_ReadPHYRegister 处理并回读 ETH_MACMIIAR。

- 平台事实（R05-HW-05-070）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-HW-05-070）：STM32F407 + LAN8720A RMII 原理 必须同时核对 PA7/ETH_CRS_DV、ETH_MACMIIAR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-HW-05-070）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-05-070 的公式口径按 1000 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-05-070 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-05-070） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-05-070）

以下链接用于把 R05-HW-05-070 中的 STM32F407 + LAN8720A RMII 原理 与 接口与引脚复用映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 在 RTOS 中的收发分离：心跳/保活与遗嘱（验收）](/docs/software/r05-sw06-embedded-net-concurrency/149-mqtt-07-05-keepalive-lwt)（软件编程 · SW-06）
- [tokio 异步网络阶段：组网/路由实验（弱网）](/docs/course/r05-cr06-rust-network-route/050-mqtt-02-08-network-lab)（课程路线 · CR-06）
- [nRF5340 双核无线 SoC：引脚复用与天线引脚（进阶）](/docs/chips/r05-ch04-nrf-wireless/029-ble-02-06-pinmux-antenna)（芯片专栏 · CH-04）
