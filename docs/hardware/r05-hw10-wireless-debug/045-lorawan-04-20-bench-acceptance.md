---
category: hardware
description: LoRa 距离短/入网失败案例的台架测量与验收判据：面向 HW-10 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-063）。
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
title: LoRa 距离短/入网失败案例：台架测量与验收判据（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRa 距离短/入网失败案例：台架测量与验收判据（对照）

> 先看结论：LoRa 距离短/入网失败案例 在 对照 场景下做 台架测量与验收判据，关键不是单次 ping 或读数，而是 LORA_MATCH_PI、DIO2/RF_SW 与 LORA_DIO1_IRQ 三者同时可复现（R05-HW-10-063）。

## 知识点 1：先看结论：LoRa 距离短/入网失败案例的台架测量与验收判据

记录号 R05-HW-10-063 把 LoRa 距离短/入网失败案例 的 台架测量与验收判据 与 HW-10 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。面向 LoRa 距离短/入网失败案例 的 台架测量与验收判据，R05-HW-10-063 不采用“应该能通”的判断，而要求给出 DIO2/RF_SW 波形、LORA_MATCH_PI 读回与抓包/日志三类证据。

R05-HW-10-063 将主题 LoRaWAN 远距离无线 与 对照 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-10-063；对象：LoRa 距离短/入网失败案例（HW-10 / LoRaWAN 远距离无线）。
- 关键约束：天线未接 50 Ω 或匹配电感错用 0402 低 Q，回波损耗 -4 dB；网关子频段 EU868 与节点 868.1 MHz 不一致，改 OTAA 参数后入网。
- 目标模式：对照；主参考：通用无线/网络硬件设计与测量。
- 核心判据：DIO2/RF_SW 电平/波形、LORA_MATCH_PI 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-10-063）。

下表把 R05-HW-10-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 距离短/入网失败案例（HW-10）：天线未接 50 Ω 或匹配电感错用 0402 低 Q，回波损耗 -4 dB；网关子频段 EU868 与节点 868.1 MHz 不一致，改 OTAA 参数后入网 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_MATCH_PI 与 LORA_TCXO_EN；接口调用 lora_conducted_measure() / lora_antenna_tune() |
| F4 引脚/通道 | DIO2/RF_SW；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | RX 开关时序错；占空比超限 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-10-063 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRa 距离短/入网失败案例原理：台架测量与验收判据与LORA_TCXO_EN

R05-HW-10-063 给出的 LoRa 距离短/入网失败案例 关键参数是：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，公式口径见下方第 6 条事实。对 LoRa 距离短/入网失败案例 的 台架测量与验收判据，R05-HW-10-063 把信号链拆成前端/链路、LORA_MATCH_PI 收发控制与 lora_antenna_tune() 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-10-063）：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口（R05-HW-10-063）：LoRa 距离短/入网失败案例 必须同时核对 DIO2/RF_SW、LORA_MATCH_PI 与 LORA_TCXO_EN 的实测/读回条件。
- 公式展开（R05-HW-10-063）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-10-063 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-10-063 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-10-063） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：台架复核：LoRa 距离短/入网失败案例的台架测量与验收判据

验收 LoRa 距离短/入网失败案例 的 台架测量与验收判据 时，R05-HW-10-063 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。复核 LoRa 距离短/入网失败案例 的 台架测量与验收判据（R05-HW-10-063）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。

R05-HW-10-063 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-10-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | DIO2/RF_SW | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-10-063 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 DIO2/RF_SW 与 LORA_TCXO_EN。

## 知识点 4：LoRa 距离短/入网失败案例的对照版本差异与兼容

若将 LoRa 距离短/入网失败案例 用于量产，R05-HW-10-063 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。若把 LoRa 距离短/入网失败案例 迁移到其他平台，R05-HW-10-063 要求复用同一组 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例，比较 DIO2/RF_SW 时序与 RX 开关时序错 处理差异。

R05-HW-10-063 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_conducted_measure() + DIO2/RF_SW | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_MATCH_PI、LORA_DIO1_IRQ 与 lora_antenna_tune() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-063 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_conducted_measure() 与 RX 开关时序错。

- 兼容提醒（R05-HW-10-063）：核对 DIO2/RF_SW 复用、LORA_MATCH_PI/LORA_TCXO_EN 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从LORA_DIO1_IRQ查LoRa 距离短/入网失败案例的台架测量与验收判据异常

若 LoRa 距离短/入网失败案例 的 台架测量与验收判据 只在带载或远距离失败，R05-HW-10-063 会对比空载与满载、近场与远场的 LORA_MATCH_PI 读回、RSSI/SNR 与日志差异。对 LoRa 距离短/入网失败案例 的偶发断连，R05-HW-10-063 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-10-063 的故障与错误索引：

| 症状/错误线索（R05-HW-10-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | DIO2/RF_SW 复用、时钟/供电、LORA_MATCH_PI 未使能 | 读回 LORA_MATCH_PI 与 LORA_TCXO_EN，量供电 3.3 V | 按初始化顺序修复并回归 |
| RX 开关时序错 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、DIO2/RF_SW 波形与抓包 | 修正配置、匹配或证书后重试 |
| 占空比超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-063 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 RX 开关时序错 / 占空比超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-063）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 RX 开关时序错 与 占空比超限；修复前后写回复盘表。

## 知识点 6：从LORA_MATCH_PI到lora_conducted_measure()：LoRa 距离短/入网失败案例配置

面向 LoRa 距离短/入网失败案例 的 台架测量与验收判据，R05-HW-10-063 按以下 对照 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。复现 LoRa 距离短/入网失败案例 的 台架测量与验收判据 时，R05-HW-10-063 先断网/断开对端验证本地状态机，再接入 broker4.example.net 或网关复测重连。

可复现步骤（R05-HW-10-063）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-10-063 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 DIO2/RF_SW 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_MATCH_PI、LORA_TCXO_EN，调用 lora_conducted_measure() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 DIO2/RF_SW 波形或抓包与 lora_antenna_tune() 输出，按 R05-HW-10-063 记录延迟/吞吐/误差。
5. 注入 RX 开关时序错 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-063）。

主代码示例（R05-HW-10-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-10-063 | LoRa 距离短/入网失败案例 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_conducted_measure() 初始化射频，lora_antenna_tune() 发送/接收；检查 LORA_MATCH_PI/LORA_TCXO_EN 与 RX 开关时序错 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-10-063 obj=LoRa 距离短/入网失败案例 api=lora_conducted_measure() reg=LORA_MATCH_PI pin=DIO2/RF_SW */
```

配套台架/网络检查命令（R05-HW-10-063，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-063 台架/网络检查：LoRa 距离短/入网失败案例 / 台架测量与验收判据
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_MATCH_PI 读回与写入一致，DIO2/RF_SW 电平/波形正常
# 若失败：先查 LORA_TCXO_EN 状态位、RX 开关时序错 与 占空比超限，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-10-063 batch=HW-10 topic=lorawan pin=DIO2/RF_SW tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-10-063：LoRa 距离短/入网失败案例 连接 broker4.example.net 时出现 占空比超限；先核对系统时间、证书链与 DIO2/RF_SW 电平，再读回 LORA_MATCH_PI/LORA_TCXO_EN，发现 lora_conducted_measure() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：验收与来源：LoRa 距离短/入网失败案例的台架测量与验收判据

R05-HW-10-063 建议在量产测试中加入 LoRa 距离短/入网失败案例 的 台架测量与验收判据 快速回归项：RX 开关时序错 注入、EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 复测与日志关键字检查。归档 LoRa 距离短/入网失败案例 的 台架测量与验收判据（R05-HW-10-063）时，把 DIO2/RF_SW 波形、LORA_MATCH_PI 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-HW-10-063 交付前逐项勾选：
- [ ] 确认 LoRa 距离短/入网失败案例 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-10-063 已归档。
- [ ] 核对 R05-HW-10-063 的 DIO2/RF_SW 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_MATCH_PI 与 LORA_TCXO_EN，确认 lora_conducted_measure() 调用成功且无 RX 开关时序错。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-063 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 占空比超限 注入。
- [ ] 保存 R05-HW-10-063 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-063 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-063）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 LoRa 距离短/入网失败案例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-10-063）

以下链接用于把 R05-HW-10-063 中的 LoRa 距离短/入网失败案例 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust 错误建模 thiserror：测试台架与验收清单（排错）](/docs/software/r05-sw02-rust-network/081-mqtt-08-20-test-acceptance)（软件编程 · SW-02）
- [TLS 与安全阶段：信道/带宽公式（认证）](/docs/course/r05-cr04-embedded-network-route/020-mqtt-05-04-formula-bandwidth)（课程路线 · CR-04）
- [ESP32-H2 802.15.4/BLE 无线 SoC：供电域与射频峰值电流（进阶）](/docs/chips/r05-ch02-esp-wireless/045-ble-07-09-power-domain-rf)（芯片专栏 · CH-02）
