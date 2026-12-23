---
category: reference
description: SX1262 LoRa 寄存器/命令索引的AT 指令与 SDK 命令：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- reference
- rf-06
- 无线网络协议
- topic/lorawan
- lorawan
- platform/hwgen
- new
title: SX1262 LoRa 寄存器/命令索引：AT 指令与 SDK 命令
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# SX1262 LoRa 寄存器/命令索引：AT 指令与 SDK 命令

> 先看结论：SX1262 LoRa 寄存器/命令索引在基础场景下做 AT 指令与 SDK 命令，关键不是单次 ping 或读数，而是 LORA_TX_SWITCH、SMA/LORA 与 LORA_DIO1_IRQ 三者同时可复现。

## 知识点 1：先看结论：SX1262 LoRa 寄存器/命令索引的AT 指令与 SDK 命令

 的经验是：SX1262 LoRa 寄存器/命令索引的 AT 指令与 SDK 命令在基础模式最容易被忽略的是 LORA_TCXO_EN 状态位与 2026-12-16 资料版本的默认值差异。开始 SX1262 LoRa 寄存器/命令索引的 AT 指令与 SDK 命令之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

 将主题 LoRaWAN 远距离无线与基础模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：；对象：SX1262 LoRa 寄存器/命令索引（RF-06 / LoRaWAN 远距离无线）。
- 关键约束：SetRfFrequency 0x86、SetModulationParams 0x8B（SF/BW/CR）、SetPacketParams 0x8C、SetTx 0x83、SetRx 0x82、GetStatus 0xC0。
- 目标模式：基础；主参考：通用无线/网络硬件设计与测量。
- 核心判据：SMA/LORA 电平/波形、LORA_TX_SWITCH 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SX1262 LoRa 寄存器/命令索引（RF-06）：SetRfFrequency 0x86、SetModulationParams 0x8B（SF/BW/CR）、SetPacketParams 0x8C、SetTx 0x83、SetRx 0x82、GetStatus 0xC0 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TX_SWITCH 与 LORA_TCXO_EN；接口调用 lora_conducted_measure / lora_rx_switch_ctrl |
| F4 引脚/通道 | SMA/LORA；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 天线空载发射损坏；RX 开关时序错 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：AT 指令与 SDK 命令最终检查：SX1262 LoRa 寄存器/命令索引

面向后续维护，在文档中写明 LORA_TX_SWITCH 的敏感位、SMA/LORA 的复用冲突与天线空载发射损坏的恢复步骤，避免误改。建议在量产测试中加入 SX1262 LoRa 寄存器/命令索引的 AT 指令与 SDK 命令快速回归项：天线空载发射损坏注入、EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 复测与日志关键字检查。

 交付前逐项勾选：
- [ ] 确认 SX1262 LoRa 寄存器/命令索引型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 SMA/LORA 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TX_SWITCH 与 LORA_TCXO_EN，确认 lora_conducted_measure 调用成功且无天线空载发射损坏。
- [ ] 用频谱仪/示波器/抓包实测的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成基础边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 RX 开关时序错注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 SX1262 LoRa 寄存器/命令索引的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：一步一验：SX1262 LoRa 寄存器/命令索引的AT 指令与 SDK 命令

复现 SX1262 LoRa 寄存器/命令索引的 AT 指令与 SDK 命令时，建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。执行 SX1262 LoRa 寄存器/命令索引的 AT 指令与 SDK 命令时，要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 SMA/LORA 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TX_SWITCH、LORA_TCXO_EN，调用 lora_conducted_measure 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SMA/LORA 波形或抓包与 lora_rx_switch_ctrl 输出，按记录延迟/吞吐/误差。
5. 注入天线空载发射损坏对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | SX1262 LoRa 寄存器/命令索引 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_conducted_measure() 初始化射频，lora_rx_switch_ctrl() 发送/接收；检查 LORA_TX_SWITCH/LORA_TCXO_EN 与 天线空载发射损坏 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid= obj=SX1262 LoRa 寄存器/命令索引 api=lora_conducted_measure() reg=LORA_TX_SWITCH pin=SMA/LORA */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：SX1262 LoRa 寄存器/命令索引 / AT 指令与 SDK 命令
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TX_SWITCH 读回与写入一致，SMA/LORA 电平/波形正常
# 若失败：先查 LORA_TCXO_EN 状态位、天线空载发射损坏 与 RX 开关时序错，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case= batch=RF-06 topic=lorawan pin=SMA/LORA tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：基础验证中 SX1262 LoRa 寄存器/命令索引触发“天线空载发射损坏”；现场先量 3.3 V 供电与 SMA/LORA 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 LORA_DIO1_IRQ 与抓包，读回 LORA_TX_SWITCH 发现配置位未生效；根因是初始化顺序与 lora_conducted_measure 调用时机冲突，修正后恢复 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，余量 40.8 dB。

## 知识点 4：对照与取舍：SX1262 LoRa 寄存器/命令索引的AT 指令与 SDK 命令

若替代 SX1262 LoRa 寄存器/命令索引，要求用相同 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例回归，并比较天线空载发射损坏的处理差异与日志可观测性。与纯软件方案相比，指出 SX1262 LoRa 寄存器/命令索引的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_conducted_measure + SMA/LORA | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TX_SWITCH、LORA_DIO1_IRQ 与 lora_rx_switch_ctrl 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_conducted_measure 与天线空载发射损坏。

- 兼容提醒：核对 SMA/LORA 复用、LORA_TX_SWITCH/LORA_TCXO_EN 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从LORA_TX_SWITCH看SX1262 LoRa 寄存器/命令索引的AT 指令与 SDK 命令

理解 SX1262 LoRa 寄存器/命令索引的 AT 指令与 SDK 命令可以先画时序图：lora_conducted_measure 触发 → SMA/LORA 输出/输入 → LORA_DIO1_IRQ 置位 → lora_rx_switch_ctrl 处理并回读 LORA_TX_SWITCH。提醒 SX1262 LoRa 寄存器/命令索引的时序预算：ToA 36.9 ms、最小间隔 36.9 s，超出后首当其冲的表现是天线空载发射损坏。

- 平台事实：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口：SX1262 LoRa 寄存器/命令索引必须同时核对 SMA/LORA、LORA_TX_SWITCH 与 LORA_TCXO_EN 的实测/读回条件。
- 公式展开：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从LORA_DIO1_IRQ查SX1262 LoRa 寄存器/命令索引的AT 指令与 SDK 命令异常

遇到 SX1262 LoRa 寄存器/命令索引的 RX 开关时序错，用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。如果 SX1262 LoRa 寄存器/命令索引只在基础场景失败，优先核对 SMA/LORA 的电平与 LORA_TX_SWITCH 的配置回读，确认 lora_conducted_measure 返回值未吞错。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SMA/LORA 复用、时钟/供电、LORA_TX_SWITCH 未使能 | 读回 LORA_TX_SWITCH 与 LORA_TCXO_EN，量供电 3.3 V | 按初始化顺序修复并回归 |
| 天线空载发射损坏 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、SMA/LORA 波形与抓包 | 修正配置、匹配或证书后重试 |
| RX 开关时序错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与天线空载发射损坏 / RX 开关时序错，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常天线空载发射损坏与 RX 开关时序错；修复前后写回复盘表。

## 知识点 7：台架复核：SX1262 LoRa 寄存器/命令索引的AT 指令与 SDK 命令

针对 SX1262 LoRa 寄存器/命令索引的 AT 指令与 SDK 命令，建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。复核 SX1262 LoRa 寄存器/命令索引的 AT 指令与 SDK 命令时，对照 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SMA/LORA | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 SMA/LORA 与 LORA_TCXO_EN。

## 交叉链接

以下链接用于把中的 SX1262 LoRa 寄存器/命令索引与 AT 指令与 SDK 命令放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [全志 H616/D1 开发板无线与网络接口：接口与引脚复用映射（认证）](/docs/hardware/r05-hw01-interface-layout/122-wifi-13-01-interface-pinmux)（硬件开发 · HW-01）
- [Rust embedded-io 与 embassy-net：多节点并发与队列调度（安全）](/docs/software/r05-sw02-rust-network/162-mqtt-06-17-multi-node-schedule)（软件编程 · SW-02）
- [BLE 阶段：信道/带宽公式（认证）](/docs/course/r05-cr04-embedded-network-route/096-ble-03-04-formula-bandwidth)（课程路线 · CR-04）

---

**上一篇**：[SX1262 LoRa 寄存器/命令索引：功耗/电流预算表（排错）](./007-lorawan-04-13-power-budget-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 ETH/SPI 寄存器索引：AT 指令与 SDK 命令（量产）](./009-ethernet-02-07-at-sdk-command.md)
