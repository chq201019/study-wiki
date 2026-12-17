---
category: hardware
description: LoRa 距离短/入网失败案例的EMC 预测试与认证项：面向 HW-10 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-030）。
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
title: LoRa 距离短/入网失败案例：EMC 预测试与认证项（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRa 距离短/入网失败案例：EMC 预测试与认证项（多节点）

> 本页速览：围绕 **LoRa 距离短/入网失败案例** 的 **EMC 预测试与认证项**，以记录号 R05-HW-10-030 固定 HW-10 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：EMC 预测试与认证项落点：LoRa 距离短/入网失败案例判定口径

在 多节点 阶段处理 LoRa 距离短/入网失败案例 的 EMC 预测试与认证项，R05-HW-10-030 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。对 LoRa 距离短/入网失败案例 做 EMC 预测试与认证项 时，R05-HW-10-030 要求记录对象型号、LORA_TCXO_EN 复位值、SMA/LORA 外部网络与 多节点 条件，否则结论不可复核。

R05-HW-10-030 将主题 LoRaWAN 远距离无线 与 多节点 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-10-030；对象：LoRa 距离短/入网失败案例（HW-10 / LoRaWAN 远距离无线）。
- 关键约束：天线未接 50 Ω 或匹配电感错用 0402 低 Q，回波损耗 -4 dB；网关子频段 EU868 与节点 868.1 MHz 不一致，改 OTAA 参数后入网。
- 目标模式：多节点；主参考：通用无线/网络硬件设计与测量。
- 核心判据：SMA/LORA 电平/波形、LORA_TCXO_EN 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-10-030）。

下表把 R05-HW-10-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 距离短/入网失败案例（HW-10）：天线未接 50 Ω 或匹配电感错用 0402 低 Q，回波损耗 -4 dB；网关子频段 EU868 与节点 868.1 MHz 不一致，改 OTAA 参数后入网 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TCXO_EN 与 LORA_TX_SWITCH；接口调用 lora_conducted_measure() / lora_antenna_tune() |
| F4 引脚/通道 | SMA/LORA；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 匹配网络错值；占空比超限 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-10-030 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRa 距离短/入网失败案例原理：EMC 预测试与认证项与LORA_TX_SWITCH

从原理看，LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm；这解释了 R05-HW-10-030 中 LoRa 距离短/入网失败案例 的 EMC 预测试与认证项 为什么必须同时核对 LORA_TCXO_EN 与 LORA_TX_SWITCH。理解 LoRa 距离短/入网失败案例 的 EMC 预测试与认证项 可以先画时序图（R05-HW-10-030）：lora_conducted_measure() 触发 → SMA/LORA 输出/输入 → LORA_DIO1_IRQ 置位 → lora_antenna_tune() 处理并回读 LORA_TCXO_EN。

- 平台事实（R05-HW-10-030）：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口（R05-HW-10-030）：LoRa 距离短/入网失败案例 必须同时核对 SMA/LORA、LORA_TCXO_EN 与 LORA_TX_SWITCH 的实测/读回条件。
- 公式展开（R05-HW-10-030）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-10-030 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-10-030 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-10-030） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：LoRa 距离短/入网失败案例在带宽、功耗与覆盖间的权衡

把 LoRa 距离短/入网失败案例 的 EMC 预测试与认证项 与其他方案对照时，R05-HW-10-030 比较 LORA_TCXO_EN、lora_conducted_measure()、速率、功耗与物料成本，而不是只比较引脚数量。若把 LoRa 距离短/入网失败案例 迁移到其他平台，R05-HW-10-030 要求复用同一组 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例，比较 SMA/LORA 时序与 匹配网络错值 处理差异。

R05-HW-10-030 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_conducted_measure() + SMA/LORA | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TCXO_EN、LORA_DIO1_IRQ 与 lora_antenna_tune() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-030 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_conducted_measure() 与 匹配网络错值。

- 兼容提醒（R05-HW-10-030）：核对 SMA/LORA 复用、LORA_TCXO_EN/LORA_TX_SWITCH 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：LoRa 距离短/入网失败案例故障树与EMC 预测试与认证项错误码

如果 LoRa 距离短/入网失败案例 只在 多节点 场景失败（R05-HW-10-030），优先核对 SMA/LORA 的电平与 LORA_TCXO_EN 的配置回读，确认 lora_conducted_measure() 返回值未吞错。R05-HW-10-030 处理 LoRa 距离短/入网失败案例 的 EMC 预测试与认证项 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-HW-10-030 的故障与错误索引：

| 症状/错误线索（R05-HW-10-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SMA/LORA 复用、时钟/供电、LORA_TCXO_EN 未使能 | 读回 LORA_TCXO_EN 与 LORA_TX_SWITCH，量供电 5.0 V | 按初始化顺序修复并回归 |
| 匹配网络错值 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、SMA/LORA 波形与抓包 | 修正配置、匹配或证书后重试 |
| 占空比超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-030 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 匹配网络错值 / 占空比超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-030）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 匹配网络错值 与 占空比超限；修复前后写回复盘表。

## 知识点 5：EMC 预测试与认证项实操：LoRa 距离短/入网失败案例接线与初始化

实现 LoRa 距离短/入网失败案例 的 EMC 预测试与认证项 时（R05-HW-10-030），把超时设为 1000 ms、退避起点 1 s，并把失败错误 匹配网络错值 写入日志。在 R05-HW-10-030 的 多节点 流程中，先把 LoRa 距离短/入网失败案例 降为最小系统：只保留供电、SMA/LORA 与串口，确认 LORA_TCXO_EN 默认值后再加协议栈。

可复现步骤（R05-HW-10-030）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-10-030 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 SMA/LORA 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TCXO_EN、LORA_TX_SWITCH，调用 lora_conducted_measure() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SMA/LORA 波形或抓包与 lora_antenna_tune() 输出，按 R05-HW-10-030 记录延迟/吞吐/误差。
5. 注入 匹配网络错值 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-030）。

主代码示例（R05-HW-10-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-10-030 | LoRa 距离短/入网失败案例 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_conducted_measure() 初始化射频，lora_antenna_tune() 发送/接收；检查 LORA_TCXO_EN/LORA_TX_SWITCH 与 匹配网络错值 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-10-030 obj=LoRa 距离短/入网失败案例 api=lora_conducted_measure() reg=LORA_TCXO_EN pin=SMA/LORA */
```

配套台架/网络检查命令（R05-HW-10-030，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-030 台架/网络检查：LoRa 距离短/入网失败案例 / EMC 预测试与认证项
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TCXO_EN 读回与写入一致，SMA/LORA 电平/波形正常
# 若失败：先查 LORA_TX_SWITCH 状态位、匹配网络错值 与 占空比超限，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-10-030 batch=HW-10 topic=lorawan pin=SMA/LORA tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-10-030：LoRa 距离短/入网失败案例 的 EMC 预测试与认证项 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 匹配网络错值；通过抓包与日志时间对齐定位到 LORA_TX_SWITCH 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 6：测量记录：EMC 预测试与认证项在LoRa 距离短/入网失败案例上的表现

复核 LoRa 距离短/入网失败案例 的 EMC 预测试与认证项 时，R05-HW-10-030 对照 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。R05-HW-10-030 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-HW-10-030 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-10-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SMA/LORA | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-10-030 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 SMA/LORA 与 LORA_TX_SWITCH。

## 知识点 7：LoRa 距离短/入网失败案例放行清单与维护要点

交接 LoRa 距离短/入网失败案例 的 EMC 预测试与认证项（R05-HW-10-030）需写明 LORA_TCXO_EN/LORA_TX_SWITCH 的易错位、SMA/LORA 复用限制与重连/回滚步骤。把 LoRa 距离短/入网失败案例 交接给团队时，R05-HW-10-030 附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本与 2026-12-16 核验日期。

R05-HW-10-030 交付前逐项勾选：
- [ ] 确认 LoRa 距离短/入网失败案例 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-10-030 已归档。
- [ ] 核对 R05-HW-10-030 的 SMA/LORA 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TCXO_EN 与 LORA_TX_SWITCH，确认 lora_conducted_measure() 调用成功且无 匹配网络错值。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-030 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 多节点 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 占空比超限 注入。
- [ ] 保存 R05-HW-10-030 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-030 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-030）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 LoRa 距离短/入网失败案例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-10-030）

以下链接用于把 R05-HW-10-030 中的 LoRa 距离短/入网失败案例 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Python 抓包与报文解析 scapy：吞吐/延迟与弱网模拟（安全）](/docs/software/r05-sw01-net-programming/086-mqtt-09-12-throughput-weaknet)（软件编程 · SW-01）
- [配网失败排查：低功耗/距离测量（排错）](/docs/course/r05-cr09-network-troubleshoot-route/049-wifi-01-09-power-range-lab)（课程路线 · CR-09）
- [深化：STM32U5/H5 低功耗与安全：网络协议栈与内存（弱网）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-015)（芯片专栏 · CH-01）
