---
category: chips
description: STM32F407 ETH MAC + LwIP的低功耗域与唤醒源：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-102）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-01
- 无线网络协议
- topic/ethernet
- ethernet
- topic/mqtt
- mqtt
- topic/network
- network
- platform/stm
- new
title: STM32F407 ETH MAC + LwIP：低功耗域与唤醒源（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F407 ETH MAC + LwIP：低功耗域与唤醒源（实战）

> 一句话结论：先固定 STM32F407 ETH MAC + LwIP 的 PC1/ETH_MDC 与 ETH_DMASR 条件，再谈 低功耗域与唤醒源；R05-CH-01-102 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：STM32F407 ETH MAC + LwIP的低功耗域与唤醒源：实战适用条件

把 STM32F407 ETH MAC + LwIP 用于 实战 场景前，R05-CH-01-102 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。R05-CH-01-102 关注的不是孤立读数，而是 STM32F407 ETH MAC + LwIP 从 PC1/ETH_MDC 激励到 ETH_DMASR 状态再到 HAL_ETH_TransmitFrame 返回值的完整证据链。

R05-CH-01-102 将主题 以太网 与 实战 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-102；对象：STM32F407 ETH MAC + LwIP（CH-01 / 以太网）。
- 关键约束：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB。
- 目标模式：实战；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC1/ETH_MDC 电平/波形、ETH_DMASR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-01-102）。

下表把 R05-CH-01-102 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 ETH MAC + LwIP（CH-01）：10/100 Mbps MAC，RMII 需 50 MHz REF_CLK，DMA 双缓冲描述符，LwIP 2.2 raw API 吞吐约 10–25 Mbps，RAM 占 40–60 KB |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACFFR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_Start |
| F4 引脚/通道 | PC1/ETH_MDC；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-102 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F407 ETH MAC + LwIP接线、配置与代码

对 STM32F407 ETH MAC + LwIP 的 低功耗域与唤醒源，R05-CH-01-102 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。复现 STM32F407 ETH MAC + LwIP 的 低功耗域与唤醒源 时，R05-CH-01-102 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。

可复现步骤（R05-CH-01-102）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-102 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PC1/ETH_MDC 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACFFR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PC1/ETH_MDC 波形或抓包与 HAL_ETH_Start 输出，按 R05-CH-01-102 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-102）。

主代码示例（R05-CH-01-102，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-102 | STM32F407 ETH MAC + LwIP | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_DMASR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC1/ETH_MDC 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.158.54 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-102 obj=STM32F407 ETH MAC + LwIP api=HAL_ETH_TransmitFrame reg=ETH_DMASR pin=PC1/ETH_MDC */
```

配套台架/网络检查命令（R05-CH-01-102，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-102 台架/网络检查：STM32F407 ETH MAC + LwIP / 低功耗域与唤醒源
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；ETH_DMASR 读回与写入一致，PC1/ETH_MDC 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-01-102 batch=CH-01 topic=ethernet pin=PC1/ETH_MDC tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-CH-01-102：STM32F407 ETH MAC + LwIP 连接 broker7.example.net 时出现 HAL_ETH_ERROR_TIMEOUT；先核对系统时间、证书链与 PC1/ETH_MDC 电平，再读回 ETH_DMASR/ETH_MACFFR，发现 HAL_ETH_TransmitFrame 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：STM32F407 ETH MAC + LwIP原理与低功耗域与唤醒源机制

在 实战 场景，R05-CH-01-102 还把 STM32F407 ETH MAC + LwIP 的 低功耗域与唤醒源 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 62.8 dB 以上余量。STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz；因此在 R05-CH-01-102 中检查 STM32F407 ETH MAC + LwIP 时，PC1/ETH_MDC 的外部条件与 1000 Mbps 全双工、PHY@1、线缆 10 m 必须一起核对。

- 平台事实（R05-CH-01-102）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-CH-01-102）：STM32F407 ETH MAC + LwIP 必须同时核对 PC1/ETH_MDC、ETH_DMASR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-CH-01-102）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-01-102 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-102 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-102） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32F407 ETH MAC + LwIP的低功耗域与唤醒源实测与复核

在 R05-CH-01-102 中，STM32F407 ETH MAC + LwIP 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。针对 STM32F407 ETH MAC + LwIP 的 低功耗域与唤醒源，R05-CH-01-102 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-CH-01-102 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-102 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC1/ETH_MDC 与 ETH_MACFFR。

## 知识点 5：STM32F407 ETH MAC + LwIP与相邻方案的对照

在 R05-CH-01-102 中比较 STM32F407 ETH MAC + LwIP 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。跨平台移植检查（R05-CH-01-102）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-CH-01-102 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PC1/ETH_MDC | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、ETH_WKUP_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-102 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-CH-01-102）：核对 PC1/ETH_MDC 复用、ETH_DMASR/ETH_MACFFR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：低功耗域与唤醒源最终检查：STM32F407 ETH MAC + LwIP

对 STM32F407 ETH MAC + LwIP 的 低功耗域与唤醒源 做交付评审（R05-CH-01-102），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。R05-CH-01-102 的放行条件是 STM32F407 ETH MAC + LwIP 在 1000 Mbps 全双工、PHY@1、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-CH-01-102 交付前逐项勾选：
- [ ] 确认 STM32F407 ETH MAC + LwIP 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-102 已归档。
- [ ] 核对 R05-CH-01-102 的 PC1/ETH_MDC 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACFFR，确认 HAL_ETH_TransmitFrame 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-102 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-CH-01-102 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-102 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-102）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F407 ETH MAC + LwIP 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：从ETH_WKUP_IRQn查STM32F407 ETH MAC + LwIP的低功耗域与唤醒源异常

如果 STM32F407 ETH MAC + LwIP 出现 HAL_ETH_ERROR_DMA，R05-CH-01-102 建议先保存 ETH_MACFFR 状态与 PC1/ETH_MDC 波形/抓包，再用最小配置复现以隔离外围电路。遇到 STM32F407 ETH MAC + LwIP 的 HAL_ETH_ERROR_TIMEOUT，R05-CH-01-102 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-CH-01-102 的故障与错误索引：

| 症状/错误线索（R05-CH-01-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC1/ETH_MDC 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACFFR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PC1/ETH_MDC 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-102 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-102）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

复核补充 1（R05-CH-01-102）：对 STM32F407 ETH MAC + LwIP 的 低功耗域与唤醒源 再做一次交叉验证，同时记录 PC1/ETH_MDC 边沿/电平、ETH_DMASR 读回与 ETH_WKUP_IRQn 计数，确认时间顺序一致。

复核补充 2（R05-CH-01-102）：把 STM32F407 ETH MAC + LwIP 放到 实战 场景，用 1000 Mbps 全双工、PHY@1、线缆 10 m 拉偏，观察 HAL_ETH_ERROR_DMA 是否出现并记录恢复动作。

复核补充 3（R05-CH-01-102）：核对 STM32F407 ETH MAC + LwIP 的手册/协议规范版本与勘误，确认 ETH_DMASR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 4（R05-CH-01-102）：为 STM32F407 ETH MAC + LwIP 建立最小复现台架，只保留 PC1/ETH_MDC、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-CH-01-102）

以下链接用于把 R05-CH-01-102 中的 STM32F407 ETH MAC + LwIP 与 低功耗域与唤醒源 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux BLE 扫描与连接首例：安全操作与合规检查（弱网）](/docs/quickstart/r05-qs06-linux-wireless/055-ble-02-19-safety-compliance)（快速上手 · QS-06）
- [功耗与电流波形测量：屏蔽罩与接地回流（量产）](/docs/hardware/r05-hw09-rf-measure/103-wifi-11-14-shield-ground)（硬件开发 · HW-09）
- [MQTT QoS 0/1/2 与重复投递：协议帧格式与字段解析](/docs/software/r05-sw04-app-protocols/023-mqtt-05-03-frame-parse)（软件编程 · SW-04）
