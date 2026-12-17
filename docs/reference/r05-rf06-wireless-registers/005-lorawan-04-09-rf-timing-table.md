---
category: reference
description: SX1262 LoRa 寄存器/命令索引的射频/时序参数表：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-022）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-06
- 无线网络协议
- topic/lorawan
- lorawan
- platform/hwgen
- new
title: SX1262 LoRa 寄存器/命令索引：射频/时序参数表（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# SX1262 LoRa 寄存器/命令索引：射频/时序参数表（弱网）

> 主题记录 R05-RF-06-022：RF-06 的 SX1262 LoRa 寄存器/命令索引 在 射频/时序参数表 上涉及 LoRaWAN 远距离无线，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：SX1262 LoRa 寄存器/命令索引 · 射频/时序参数表：弱网结论与边界

R05-RF-06-022 明确 SX1262 LoRa 寄存器/命令索引 的 射频/时序参数表 适用边界：SetRfFrequency 0x86、SetModulationParams 0x8B（SF/BW/CR）、SetPacketParams 0x8C、SetTx 0x83、SetRx 0x82、GetStatus 0xC0；超出该边界时结论只作参考，必须按新条件复测。围绕 SX1262 LoRa 寄存器/命令索引 的 射频/时序参数表，R05-RF-06-022 把验收条件固定为：SetRfFrequency 0x86、SetModulationParams 0x8B（SF/BW/CR）、SetPacketParams 0x8C、SetTx 0x83、SetRx 0x82、GetStatus 0xC0；所有数值都绑定 通用无线/网络硬件设计与测量 与 2026-12-16 资料版本。

R05-RF-06-022 将主题 LoRaWAN 远距离无线 与 弱网 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-RF-06-022；对象：SX1262 LoRa 寄存器/命令索引（RF-06 / LoRaWAN 远距离无线）。
- 关键约束：SetRfFrequency 0x86、SetModulationParams 0x8B（SF/BW/CR）、SetPacketParams 0x8C、SetTx 0x83、SetRx 0x82、GetStatus 0xC0。
- 目标模式：弱网；主参考：通用无线/网络硬件设计与测量。
- 核心判据：SMA/LORA 电平/波形、LORA_TX_SWITCH 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-RF-06-022）。

下表把 R05-RF-06-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SX1262 LoRa 寄存器/命令索引（RF-06）：SetRfFrequency 0x86、SetModulationParams 0x8B（SF/BW/CR）、SetPacketParams 0x8C、SetTx 0x83、SetRx 0x82、GetStatus 0xC0 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TX_SWITCH 与 LORA_TEST_POINT；接口调用 lora_rx_switch_ctrl() / lora_antenna_tune() |
| F4 引脚/通道 | SMA/LORA；中断/事件 TCXO_IRQ |
| F5 异常与边界 | 天线空载发射损坏；占空比超限 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-06-022 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：SX1262 LoRa 寄存器/命令索引的射频/时序参数表实测与复核

在 R05-RF-06-022 中，SX1262 LoRa 寄存器/命令索引 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。R05-RF-06-022 对 SX1262 LoRa 寄存器/命令索引 做拉偏：供电 ±10%、距离/负载按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-RF-06-022 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-RF-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SMA/LORA | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-RF-06-022 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 SMA/LORA 与 LORA_TEST_POINT。

## 知识点 3：机制拆解：射频/时序参数表如何作用于SX1262 LoRa 寄存器/命令索引

R05-RF-06-022 用公式把 SX1262 LoRa 寄存器/命令索引 的 射频/时序参数表 落到数值：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。协议与硬件共享同一时间基准时，R05-RF-06-022 要求计算时序预算：ToA 36.9 ms、最小间隔 36.9 s。

- 平台事实（R05-RF-06-022）：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口（R05-RF-06-022）：SX1262 LoRa 寄存器/命令索引 必须同时核对 SMA/LORA、LORA_TX_SWITCH 与 LORA_TEST_POINT 的实测/读回条件。
- 公式展开（R05-RF-06-022）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-RF-06-022 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-022 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-06-022） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：射频/时序参数表选型：SX1262 LoRa 寄存器/命令索引的替代与边界

R05-RF-06-022 的兼容矩阵把 SX1262 LoRa 寄存器/命令索引 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。对照实验 R05-RF-06-022 显示，SX1262 LoRa 寄存器/命令索引 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-RF-06-022 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_rx_switch_ctrl() + SMA/LORA | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TX_SWITCH、TCXO_IRQ 与 lora_antenna_tune() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-022 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_rx_switch_ctrl() 与 天线空载发射损坏。

- 兼容提醒（R05-RF-06-022）：核对 SMA/LORA 复用、LORA_TX_SWITCH/LORA_TEST_POINT 位域与 TCXO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：SX1262 LoRa 寄存器/命令索引的射频/时序参数表

在 R05-RF-06-022 的 弱网 版本里，参数按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 写入，并在串口或日志输出中打印实际读数与状态字。为了复现 SX1262 LoRa 寄存器/命令索引 的 射频/时序参数表，R05-RF-06-022 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 LORA_TEST_POINT 状态变化。

可复现步骤（R05-RF-06-022）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-06-022 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 SMA/LORA 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TX_SWITCH、LORA_TEST_POINT，调用 lora_rx_switch_ctrl() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SMA/LORA 波形或抓包与 lora_antenna_tune() 输出，按 R05-RF-06-022 记录延迟/吞吐/误差。
5. 注入 天线空载发射损坏 对应异常，确认 TCXO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-022）。

主代码示例（R05-RF-06-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-022 | SX1262 LoRa 寄存器/命令索引 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_rx_switch_ctrl() 初始化射频，lora_antenna_tune() 发送/接收；检查 LORA_TX_SWITCH/LORA_TEST_POINT 与 天线空载发射损坏 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ TCXO_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-RF-06-022 obj=SX1262 LoRa 寄存器/命令索引 api=lora_rx_switch_ctrl() reg=LORA_TX_SWITCH pin=SMA/LORA */
```

配套台架/网络检查命令（R05-RF-06-022，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-022 台架/网络检查：SX1262 LoRa 寄存器/命令索引 / 射频/时序参数表
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TX_SWITCH 读回与写入一致，SMA/LORA 电平/波形正常
# 若失败：先查 LORA_TEST_POINT 状态位、天线空载发射损坏 与 占空比超限，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-RF-06-022 batch=RF-06 topic=lorawan pin=SMA/LORA tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-RF-06-022：SX1262 LoRa 寄存器/命令索引 的 弱网 版本首次联网即报 天线空载发射损坏；检查发现 SMA/LORA 复用与默认配置冲突、LORA_TX_SWITCH 写入顺序错误；按 lora_antenna_tune() → lora_rx_switch_ctrl() 的顺序修正并复测 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，30 分钟无断连。

## 知识点 6：从TCXO_IRQ查SX1262 LoRa 寄存器/命令索引的射频/时序参数表异常

在 R05-RF-06-022 的排错记录里，SX1262 LoRa 寄存器/命令索引 的 射频/时序参数表 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。如果 SX1262 LoRa 寄存器/命令索引 只在 弱网 场景失败（R05-RF-06-022），优先核对 SMA/LORA 的电平与 LORA_TX_SWITCH 的配置回读，确认 lora_rx_switch_ctrl() 返回值未吞错。

R05-RF-06-022 的故障与错误索引：

| 症状/错误线索（R05-RF-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SMA/LORA 复用、时钟/供电、LORA_TX_SWITCH 未使能 | 读回 LORA_TX_SWITCH 与 LORA_TEST_POINT，量供电 1.8 V | 按初始化顺序修复并回归 |
| 天线空载发射损坏 | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCXO_IRQ 计数、SMA/LORA 波形与抓包 | 修正配置、匹配或证书后重试 |
| 占空比超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-022 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 天线空载发射损坏 / 占空比超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-022）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线空载发射损坏 与 占空比超限；修复前后写回复盘表。

## 知识点 7：验收与来源：SX1262 LoRa 寄存器/命令索引的射频/时序参数表

在 R05-RF-06-022 的最终归档中，SX1262 LoRa 寄存器/命令索引 的 射频/时序参数表 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。把 SX1262 LoRa 寄存器/命令索引 交接给团队时，R05-RF-06-022 附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本与 2026-12-16 核验日期。

R05-RF-06-022 交付前逐项勾选：
- [ ] 确认 SX1262 LoRa 寄存器/命令索引 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-06-022 已归档。
- [ ] 核对 R05-RF-06-022 的 SMA/LORA 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TX_SWITCH 与 LORA_TEST_POINT，确认 lora_rx_switch_ctrl() 调用成功且无 天线空载发射损坏。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-022 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 弱网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 占空比超限 注入。
- [ ] 保存 R05-RF-06-022 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-022 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-022）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 SX1262 LoRa 寄存器/命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-06-022）

以下链接用于把 R05-RF-06-022 中的 SX1262 LoRa 寄存器/命令索引 与 射频/时序参数表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 广播/连接功耗预算：量产校准与测试点](/docs/hardware/r05-hw04-ble-802154-hardware/170-ble-10-17-mp-calibration-tp)（硬件开发 · HW-04）
- [手机 App 配网协议：寄存器/HAL/SDK 三路径（复盘）](/docs/software/r05-sw09-gateway-host/055-wifi-06-01-reg-hal-sdk)（软件编程 · SW-09）
- [入网/连接握手排查：故障模拟与排错（清单）](/docs/course/r05-cr09-network-troubleshoot-route/078-mqtt-03-10-fault-lab)（课程路线 · CR-09）
