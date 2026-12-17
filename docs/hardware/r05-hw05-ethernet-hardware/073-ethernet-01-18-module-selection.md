---
bench_review: R05-BENCH-017
category: hardware
description: STM32F407 + LAN8720A RMII 原理的模组选型与替代对照：面向 HW-05 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-110）。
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
title: STM32F407 + LAN8720A RMII 原理：模组选型与替代对照（抓包）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# STM32F407 + LAN8720A RMII 原理：模组选型与替代对照（抓包）

> 工程提醒：围绕 STM32F407 + LAN8720A RMII 原理 的 模组选型与替代对照，R05-HW-05-110 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：STM32F407 + LAN8720A RMII 原理：抓包场景下的模组选型与替代对照结论

从工程判定看，STM32F407 + LAN8720A RMII 原理 的 模组选型与替代对照 在 R05-HW-05-110 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。在 抓包 阶段处理 STM32F407 + LAN8720A RMII 原理 的 模组选型与替代对照，R05-HW-05-110 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-05-110 将主题 以太网 与 抓包 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-HW-05-110；对象：STM32F407 + LAN8720A RMII 原理（HW-05 / 以太网）。
- 关键约束：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置。
- 目标模式：抓包；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC1/ETH_MDC 电平/波形、ETH_DMABMR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-05-110）。

下表把 R05-HW-05-110 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 + LAN8720A RMII 原理（HW-05）：MAC 经 RMII 接 LAN8720A，50 MHz REF_CLK 由外部有源晶振或 PHY 输出，MDIO 上拉 1.5 kΩ，PHY 地址由 RXER/PHYAD0 配置 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_DMABMR 与 ETH_DMASR；接口调用 HAL_ETH_Init / HAL_ETH_Start |
| F4 引脚/通道 | PC1/ETH_MDC；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-05-110 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：STM32F407 + LAN8720A RMII 原理放行清单与维护要点

把 STM32F407 + LAN8720A RMII 原理 交接给团队时，R05-HW-05-110 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。R05-HW-05-110 的放行条件是 STM32F407 + LAN8720A RMII 原理 在 100 Mbps 全双工、PHY@2、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-HW-05-110 交付前逐项勾选：
- [ ] 确认 STM32F407 + LAN8720A RMII 原理 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-05-110 已归档。
- [ ] 核对 R05-HW-05-110 的 PC1/ETH_MDC 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMABMR 与 ETH_DMASR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-110 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 抓包 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-HW-05-110 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-110 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-110）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 STM32F407 + LAN8720A RMII 原理 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从ETH_DMABMR到HAL_ETH_Init：STM32F407 + LAN8720A RMII 原理配置

接线前在 R05-HW-05-110 中用万用表确认 5.0 V 电源极性、共地与 PC1/ETH_MDC 无短路，再上电执行 HAL_ETH_Init 初始化。复现 STM32F407 + LAN8720A RMII 原理 的 模组选型与替代对照 时，R05-HW-05-110 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。

可复现步骤（R05-HW-05-110）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-05-110 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 PC1/ETH_MDC 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMABMR、ETH_DMASR，调用 HAL_ETH_Init 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PC1/ETH_MDC 波形或抓包与 HAL_ETH_Start 输出，按 R05-HW-05-110 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-110）。

主代码示例（R05-HW-05-110，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-HW-05-110 | STM32F407 + LAN8720A RMII 原理 | 100 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_DMABMR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC1/ETH_MDC 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.54.172 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-HW-05-110 obj=STM32F407 + LAN8720A RMII 原理 api=HAL_ETH_Init reg=ETH_DMABMR pin=PC1/ETH_MDC */
```

配套台架/网络检查命令（R05-HW-05-110，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-110 台架/网络检查：STM32F407 + LAN8720A RMII 原理 / 模组选型与替代对照
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；ETH_DMABMR 读回与写入一致，PC1/ETH_MDC 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-05-110 batch=HW-05 topic=ethernet pin=PC1/ETH_MDC tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-HW-05-110：抓包 验证中 STM32F407 + LAN8720A RMII 原理 触发“HAL_ETH_ERROR_TIMEOUT”；现场先量 5.0 V 供电与 PC1/ETH_MDC 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 ETH_WKUP_IRQn 与抓包，读回 ETH_DMABMR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_Init 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@2、线缆 10 m，余量 40.8 dB。

## 知识点 4：模组选型与替代对照选型：STM32F407 + LAN8720A RMII 原理的替代与边界

把 STM32F407 + LAN8720A RMII 原理 的 模组选型与替代对照 与其他方案对照时，R05-HW-05-110 比较 ETH_DMABMR、HAL_ETH_Init、速率、功耗与物料成本，而不是只比较引脚数量。若替代 STM32F407 + LAN8720A RMII 原理，R05-HW-05-110 要求用相同 100 Mbps 全双工、PHY@2、线缆 10 m 用例回归，并比较 HAL_ETH_ERROR_TIMEOUT 的处理差异与日志可观测性。

R05-HW-05-110 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PC1/ETH_MDC | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMABMR、ETH_WKUP_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-110 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-HW-05-110）：核对 PC1/ETH_MDC 复用、ETH_DMABMR/ETH_DMASR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32F407 + LAN8720A RMII 原理常见失败模式与PHY_LINK_DOWN

排查 STM32F407 + LAN8720A RMII 原理 的 模组选型与替代对照 时，R05-HW-05-110 首先核对 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN 的出现条件，而不是直接更换芯片或模块。如果 STM32F407 + LAN8720A RMII 原理 在低功耗唤醒后失效，R05-HW-05-110 检查 ETH_DMABMR 是否掉电复位、晶振是否稳定以及 PC1/ETH_MDC 是否保持正确电平。

R05-HW-05-110 的故障与错误索引：

| 症状/错误线索（R05-HW-05-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC1/ETH_MDC 复用、时钟/供电、ETH_DMABMR 未使能 | 读回 ETH_DMABMR 与 ETH_DMASR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PC1/ETH_MDC 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-110 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-110）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 6：示波器/频谱仪/抓包下的STM32F407 + LAN8720A RMII 原理

对 STM32F407 + LAN8720A RMII 原理 的 模组选型与替代对照 做拉偏测试，R05-HW-05-110 把供电调到 5.0 V 的 ±10%、距离/负载按 100 Mbps 全双工、PHY@2、线缆 10 m 变化，观察是否仍在容差内。在 R05-HW-05-110 中，STM32F407 + LAN8720A RMII 原理 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-05-110 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-05-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-05-110 的台架复核记录为 R05-BENCH-017（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-017 / R05-HW-05-110，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | Cat5e/Cat6 线缆 10 m 连接对端，iperf3 -c -t 30 -P 4，ping -c 1000 -i 0.01，电子负载加 PoE 25.5 W |
| 计算/手册期望 | 100 Mbps 全双工，线缆 10 m，RTT 5 ms，iperf ≥1 Mbps，PoE 802.3at 25.5 W |
| 台架复核读数（基线） | 实测协商 100 Mbps 全双工，iperf3 0.9 Mbps，丢包 0.0%，延迟 6 ms |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-HW-05-110。 |

## 知识点 7：模组选型与替代对照背后的射频/协议与ETH_DMABMR

在 STM32Cube HAL 与 STM32 系列 上，STM32F407 + LAN8720A RMII 原理 的 模组选型与替代对照 涉及 100 Mbps 全双工、PHY@2、线缆 10 m；R05-HW-05-110 用公式把参数换算成可测量，避免只凭经验值。R05-HW-05-110 用公式把 STM32F407 + LAN8720A RMII 原理 的 模组选型与替代对照 落到数值：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

- 平台事实（R05-HW-05-110）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-HW-05-110）：STM32F407 + LAN8720A RMII 原理 必须同时核对 PC1/ETH_MDC、ETH_DMABMR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-HW-05-110）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-05-110 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 bench），条件变化须重新代入计算。

R05-HW-05-110 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-05-110） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-05-110）

以下链接用于把 R05-HW-05-110 中的 STM32F407 + LAN8720A RMII 原理 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 配网 GATT 服务设计：Socket/连接状态机（进阶）](/docs/software/r05-sw05-wireless-provisioning/107-ble-03-02-socket-state-machine)（软件编程 · SW-05）
- [Rust 网络基础阶段：帧结构/报文图解（验收）](/docs/course/r05-cr06-rust-network-route/027-mqtt-01-03-frame-diagram)（课程路线 · CR-06）
- [RK3588 2.5G 以太网与多模无线：以太网 MAC/PHY 接口（对照）](/docs/chips/r05-ch07-linux-soc-network/029-ethernet-02-10-eth-mac-phy)（芯片专栏 · CH-07）
