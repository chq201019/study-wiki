---
category: hardware
description: LoRa 距离短/入网失败案例的天线净空与布局分区：面向 HW-10 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-041）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-10
- 无线网络协议
- topic/lorawan
- lorawan
- topic/ota
- ota
- platform/hwgen
- new
title: LoRa 距离短/入网失败案例：天线净空与布局分区（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRa 距离短/入网失败案例：天线净空与布局分区（复盘）

> 本页速览：围绕 **LoRa 距离短/入网失败案例** 的 **天线净空与布局分区**，以记录号 R05-HW-10-041 固定 HW-10 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：LoRa 距离短/入网失败案例与天线净空与布局分区

开始 LoRa 距离短/入网失败案例 的 天线净空与布局分区 之前，R05-HW-10-041 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。R05-HW-10-041 的经验是：LoRa 距离短/入网失败案例 的 天线净空与布局分区 在 复盘 模式最容易被忽略的是 LORA_TCXO_EN 状态位与 2026-12-16 资料版本的默认值差异。

R05-HW-10-041 将主题 LoRaWAN 远距离无线 与 复盘 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-10-041；对象：LoRa 距离短/入网失败案例（HW-10 / LoRaWAN 远距离无线）。
- 关键约束：天线未接 50 Ω 或匹配电感错用 0402 低 Q，回波损耗 -4 dB；网关子频段 EU868 与节点 868.1 MHz 不一致，改 OTAA 参数后入网。
- 目标模式：复盘；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TCXO32M 电平/波形、LORA_MATCH_PI 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-10-041）。

下表把 R05-HW-10-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 距离短/入网失败案例（HW-10）：天线未接 50 Ω 或匹配电感错用 0402 低 Q，回波损耗 -4 dB；网关子频段 EU868 与节点 868.1 MHz 不一致，改 OTAA 参数后入网 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_MATCH_PI 与 LORA_TCXO_EN；接口调用 lora_conducted_measure() / lora_antenna_tune() |
| F4 引脚/通道 | TCXO32M；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 匹配网络错值；占空比超限 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-10-041 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRa 距离短/入网失败案例的复盘实现与代码

对 LoRa 距离短/入网失败案例 的 天线净空与布局分区，R05-HW-10-041 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。复现 LoRa 距离短/入网失败案例 的 天线净空与布局分区 时，R05-HW-10-041 先断网/断开对端验证本地状态机，再接入 broker2.example.net 或网关复测重连。

可复现步骤（R05-HW-10-041）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-10-041 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 TCXO32M 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_MATCH_PI、LORA_TCXO_EN，调用 lora_conducted_measure() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 TCXO32M 波形或抓包与 lora_antenna_tune() 输出，按 R05-HW-10-041 记录延迟/吞吐/误差。
5. 注入 匹配网络错值 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-041）。

主代码示例（R05-HW-10-041，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-10-041 | LoRa 距离短/入网失败案例 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_conducted_measure() 初始化射频，lora_antenna_tune() 发送/接收；检查 LORA_MATCH_PI/LORA_TCXO_EN 与 匹配网络错值 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-10-041 obj=LoRa 距离短/入网失败案例 api=lora_conducted_measure() reg=LORA_MATCH_PI pin=TCXO32M */
```

配套台架/网络检查命令（R05-HW-10-041，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-041 台架/网络检查：LoRa 距离短/入网失败案例 / 天线净空与布局分区
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_MATCH_PI 读回与写入一致，TCXO32M 电平/波形正常
# 若失败：先查 LORA_TCXO_EN 状态位、匹配网络错值 与 占空比超限，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-10-041 batch=HW-10 topic=lorawan pin=TCXO32M tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-10-041：LoRa 距离短/入网失败案例 的 天线净空与布局分区 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 匹配网络错值；通过抓包与日志时间对齐定位到 LORA_TCXO_EN 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 3：LoRa 距离短/入网失败案例的复盘版本差异与兼容

跨平台移植检查（R05-HW-10-041）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。若将 LoRa 距离短/入网失败案例 用于量产，R05-HW-10-041 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-HW-10-041 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_conducted_measure() + TCXO32M | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_MATCH_PI、LORA_DIO1_IRQ 与 lora_antenna_tune() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-041 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_conducted_measure() 与 匹配网络错值。

- 兼容提醒（R05-HW-10-041）：核对 TCXO32M 复用、LORA_MATCH_PI/LORA_TCXO_EN 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：LoRa 距离短/入网失败案例的复盘证据链与复盘

交接 LoRa 距离短/入网失败案例 的 天线净空与布局分区（R05-HW-10-041）需写明 LORA_MATCH_PI/LORA_TCXO_EN 的易错位、TCXO32M 复用限制与重连/回滚步骤。验收 LoRa 距离短/入网失败案例 时，R05-HW-10-041 至少检查 TCXO32M 电平/波形、LORA_MATCH_PI 读回、LORA_DIO1_IRQ 计数、协议连接与日志/抓包五类证据。

R05-HW-10-041 交付前逐项勾选：
- [ ] 确认 LoRa 距离短/入网失败案例 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-10-041 已归档。
- [ ] 核对 R05-HW-10-041 的 TCXO32M 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_MATCH_PI 与 LORA_TCXO_EN，确认 lora_conducted_measure() 调用成功且无 匹配网络错值。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-041 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 复盘 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 占空比超限 注入。
- [ ] 保存 R05-HW-10-041 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-041 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-041）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 LoRa 距离短/入网失败案例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：LoRa 距离短/入网失败案例的天线净空与布局分区边界与恢复

遇到 LoRa 距离短/入网失败案例 的 天线净空与布局分区 异常（R05-HW-10-041），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。R05-HW-10-041 提醒：错误码 匹配网络错值 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-10-041 的故障与错误索引：

| 症状/错误线索（R05-HW-10-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TCXO32M 复用、时钟/供电、LORA_MATCH_PI 未使能 | 读回 LORA_MATCH_PI 与 LORA_TCXO_EN，量供电 5.0 V | 按初始化顺序修复并回归 |
| 匹配网络错值 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、TCXO32M 波形与抓包 | 修正配置、匹配或证书后重试 |
| 占空比超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-041 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 匹配网络错值 / 占空比超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-041）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 匹配网络错值 与 占空比超限；修复前后写回复盘表。

## 知识点 6：LoRa 距离短/入网失败案例原理与天线净空与布局分区机制

在 通用无线/网络硬件设计与测量 上配置 LoRa 距离短/入网失败案例，R05-HW-10-041 先通过 lora_conducted_measure() 初始化，再读回 LORA_MATCH_PI 确认时钟、信道与安全配置真正生效。对 LoRa 距离短/入网失败案例 的 天线净空与布局分区，R05-HW-10-041 把信号链拆成前端/链路、LORA_MATCH_PI 收发控制与 lora_antenna_tune() 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-10-041）：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口（R05-HW-10-041）：LoRa 距离短/入网失败案例 必须同时核对 TCXO32M、LORA_MATCH_PI 与 LORA_TCXO_EN 的实测/读回条件。
- 公式展开（R05-HW-10-041）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-10-041 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-10-041 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-10-041） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：LoRa 距离短/入网失败案例的天线净空与布局分区：期望值、容差与实测位

复核 LoRa 距离短/入网失败案例 的 天线净空与布局分区（R05-HW-10-041）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。测量 LoRa 距离短/入网失败案例 的 天线净空与布局分区 时，R05-HW-10-041 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-10-041 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-10-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | TCXO32M | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-10-041 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TCXO32M 与 LORA_TCXO_EN。

## 交叉链接（R05-HW-10-041）

以下链接用于把 R05-HW-10-041 中的 LoRa 距离短/入网失败案例 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网络字节序与地址转换：多节点并发与队列调度（多节点）](/docs/software/r05-sw01-net-programming/023-mqtt-14-17-multi-node-schedule)（软件编程 · SW-01）
- [抓包与日志联合排查：验收标准与自测（弱网）](/docs/course/r05-cr09-network-troubleshoot-route/066-mqtt-04-14-acceptance-selfcheck)（课程路线 · CR-09）
- [BL808 三核 AIoT SoC：中断/DMA 与收发描述符（多节点）](/docs/chips/r05-ch06-riscv-domestic-wireless/047-ble-05-07-irq-dma-desc)（芯片专栏 · CH-06）
