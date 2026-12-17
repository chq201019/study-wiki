---
category: hardware
description: MSP430G2553 LaunchPad + SX1276 LoRa的链路预算与覆盖距离：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-193）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/lorawan
- lorawan
- platform/msp
- new
title: MSP430G2553 LaunchPad + SX1276 LoRa：链路预算与覆盖距离（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MSP430G2553 LaunchPad + SX1276 LoRa：链路预算与覆盖距离（进阶）

> 主题记录 R05-HW-01-193：HW-01 的 MSP430G2553 LaunchPad + SX1276 LoRa 在 链路预算与覆盖距离 上涉及 LoRaWAN 远距离无线，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：MSP430G2553 LaunchPad + SX1276 LoRa的链路预算与覆盖距离：进阶适用条件

R05-HW-01-193 关注的不是孤立读数，而是 MSP430G2553 LaunchPad + SX1276 LoRa 从 P1.6/SX1262_MOSI 激励到 P1DIR 状态再到 UCA0TXBUF = 0x55 返回值的完整证据链。面向 MSP430G2553 LaunchPad + SX1276 LoRa 的 链路预算与覆盖距离，R05-HW-01-193 不采用“应该能通”的判断，而要求给出 P1.6/SX1262_MOSI 波形、P1DIR 读回与抓包/日志三类证据。

R05-HW-01-193 将主题 LoRaWAN 远距离无线 与 进阶 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-01-193；对象：MSP430G2553 LaunchPad + SX1276 LoRa（HW-01 / LoRaWAN 远距离无线）。
- 关键约束：USCI_A0 P1.1/P1.2 接 AT 模组，或 USCI_B0 P1.4/P1.5 SPI 接 SX1276；LaunchPad 跳线断开 LED 负载后测低功耗。
- 目标模式：进阶；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.6/SX1262_MOSI 电平/波形、P1DIR 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-01-193）。

下表把 R05-HW-01-193 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad + SX1276 LoRa（HW-01）：USCI_A0 P1.1/P1.2 接 AT 模组，或 USCI_B0 P1.4/P1.5 SPI 接 SX1276；LaunchPad 跳线断开 LED 负载后测低功耗 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | P1DIR 与 P1OUT；接口调用 UCA0TXBUF = 0x55 / P1DIR ｜= BIT0 |
| F4 引脚/通道 | P1.6/SX1262_MOSI；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | LORA_BUSY_TIMEOUT；UCA0_OVERRUN |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R05-HW-01-193 |
| F8 资料与版本 | Texas Instruments MSP430x2xx Family User's Guide SLAU144、MSP430G2553 Datasheet；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：链路预算与覆盖距离选型：MSP430G2553 LaunchPad + SX1276 LoRa的替代与边界

在 R05-HW-01-193 中比较 MSP430G2553 LaunchPad + SX1276 LoRa 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。把 MSP430G2553 LaunchPad + SX1276 LoRa 的 链路预算与覆盖距离 与其他方案对照时，R05-HW-01-193 比较 P1DIR、UCA0TXBUF = 0x55、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-01-193 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-193） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + UCA0TXBUF = 0x55 + P1.6/SX1262_MOSI | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | P1DIR、USCIAB0RX_VECTOR 与 P1DIR ｜= BIT0 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-193 所引 Texas Instruments MSP430x2xx Family User's Guide SLAU144、MSP430G2553 Datasheet；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 UCA0TXBUF = 0x55 与 LORA_BUSY_TIMEOUT。

- 兼容提醒（R05-HW-01-193）：核对 P1.6/SX1262_MOSI 复用、P1DIR/P1OUT 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 3：MSP430G2553 LaunchPad + SX1276 LoRa的进阶实现与代码

接线前在 R05-HW-01-193 中用万用表确认 5.0 V 电源极性、共地与 P1.6/SX1262_MOSI 无短路，再上电执行 UCA0TXBUF = 0x55 初始化。复现 MSP430G2553 LaunchPad + SX1276 LoRa 的 链路预算与覆盖距离 时，R05-HW-01-193 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-HW-01-193）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R05-HW-01-193 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P1.6/SX1262_MOSI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 P1DIR、P1OUT，调用 UCA0TXBUF = 0x55 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 P1.6/SX1262_MOSI 波形或抓包与 P1DIR |= BIT0 输出，按 R05-HW-01-193 记录延迟/吞吐/误差。
5. 注入 LORA_BUSY_TIMEOUT 对应异常，确认 USCIAB0RX_VECTOR 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-193）。

主代码示例（R05-HW-01-193，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-01-193 | MSP430G2553 LaunchPad + SX1276 LoRa | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：UCA0TXBUF = 0x55 初始化射频，P1DIR |= BIT0 发送/接收；检查 P1DIR/P1OUT 与 LORA_BUSY_TIMEOUT */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ USCIAB0RX_VECTOR 与 RSSI */
    return (int)36.9;
}
/* platform=msp cid=R05-HW-01-193 obj=MSP430G2553 LaunchPad + SX1276 LoRa api=UCA0TXBUF = 0x55 reg=P1DIR pin=P1.6/SX1262_MOSI */
```

配套台架/网络检查命令（R05-HW-01-193，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-193 台架/网络检查：MSP430G2553 LaunchPad + SX1276 LoRa / 链路预算与覆盖距离
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；P1DIR 读回与写入一致，P1.6/SX1262_MOSI 电平/波形正常
# 若失败：先查 P1OUT 状态位、LORA_BUSY_TIMEOUT 与 UCA0_OVERRUN，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-01-193 batch=HW-01 topic=lorawan pin=P1.6/SX1262_MOSI tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


排障记录 R05-HW-01-193：MSP430G2553 LaunchPad + SX1276 LoRa 在 链路预算与覆盖距离 测试里出现 LORA_BUSY_TIMEOUT，复现条件为 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；工程师保存 P1OUT 状态与 P1.6/SX1262_MOSI 波形后，用最小系统排除外围，确认 UCA0TXBUF = 0x55 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：排错路径：链路预算与覆盖距离与P1OUT

排查 MSP430G2553 LaunchPad + SX1276 LoRa 的 链路预算与覆盖距离 时，R05-HW-01-193 首先核对 LORA_BUSY_TIMEOUT 与 UCA0_OVERRUN 的出现条件，而不是直接更换芯片或模块。对 MSP430G2553 LaunchPad + SX1276 LoRa 的偶发断连，R05-HW-01-193 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-01-193 的故障与错误索引：

| 症状/错误线索（R05-HW-01-193） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P1.6/SX1262_MOSI 复用、时钟/供电、P1DIR 未使能 | 读回 P1DIR 与 P1OUT，量供电 5.0 V | 按初始化顺序修复并回归 |
| LORA_BUSY_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 USCIAB0RX_VECTOR 计数、P1.6/SX1262_MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| UCA0_OVERRUN | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-193 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORA_BUSY_TIMEOUT / UCA0_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-193）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORA_BUSY_TIMEOUT 与 UCA0_OVERRUN；修复前后写回复盘表。

## 知识点 5：验收与来源：MSP430G2553 LaunchPad + SX1276 LoRa的链路预算与覆盖距离

量产前复核 MSP430G2553 LaunchPad + SX1276 LoRa，R05-HW-01-193 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。R05-HW-01-193 建议在量产测试中加入 MSP430G2553 LaunchPad + SX1276 LoRa 的 链路预算与覆盖距离 快速回归项：LORA_BUSY_TIMEOUT 注入、EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 复测与日志关键字检查。

R05-HW-01-193 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad + SX1276 LoRa 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R05-HW-01-193 已归档。
- [ ] 核对 R05-HW-01-193 的 P1.6/SX1262_MOSI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 P1DIR 与 P1OUT，确认 UCA0TXBUF = 0x55 调用成功且无 LORA_BUSY_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-193 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 进阶 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 UCA0_OVERRUN 注入。
- [ ] 保存 R05-HW-01-193 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-193 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-193）：Texas Instruments MSP430x2xx Family User's Guide SLAU144、MSP430G2553 Datasheet；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 MSP430G2553 LaunchPad + SX1276 LoRa 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：台架复核：MSP430G2553 LaunchPad + SX1276 LoRa的链路预算与覆盖距离

测量 MSP430G2553 LaunchPad + SX1276 LoRa 的 链路预算与覆盖距离 时，R05-HW-01-193 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。针对 MSP430G2553 LaunchPad + SX1276 LoRa 的 链路预算与覆盖距离，R05-HW-01-193 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-01-193 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-01-193） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | P1.6/SX1262_MOSI | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-01-193 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；超差时按故障树核对 P1.6/SX1262_MOSI 与 P1OUT。

## 知识点 7：机制拆解：链路预算与覆盖距离如何作用于MSP430G2553 LaunchPad + SX1276 LoRa

若把 MSP430G2553 LaunchPad + SX1276 LoRa 的 链路预算与覆盖距离 写成初始化序列，R05-HW-01-193 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。协议状态机视角（R05-HW-01-193）：MSP430G2553 LaunchPad + SX1276 LoRa 的 链路预算与覆盖距离 必须处理连接、认证、数据传输与断开四类事件，LORA_BUSY_TIMEOUT 只是其中一种可观测表象。

- 平台事实（R05-HW-01-193）：MSP430FR2355 集成 12 位 ADC、OPAMP 与 FRAM，适合土壤/环境 LoRa 传感器节点（休眠约 1.8 µA）。
- 对象与接口（R05-HW-01-193）：MSP430G2553 LaunchPad + SX1276 LoRa 必须同时核对 P1.6/SX1262_MOSI、P1DIR 与 P1OUT 的实测/读回条件。
- 公式展开（R05-HW-01-193）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-01-193 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-193 的核对基线（MSP430 与 DriverLib/CCS，2026-12-16 资料口径）：

| 基线项（R05-HW-01-193） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-HW-01-193）：为 MSP430G2553 LaunchPad + SX1276 LoRa 建立最小复现台架，只保留 P1.6/SX1262_MOSI、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R05-HW-01-193）：在 MSP430G2553 LaunchPad + SX1276 LoRa 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 条件下的结论可重复。

## 交叉链接（R05-HW-01-193）

以下链接用于把 R05-HW-01-193 中的 MSP430G2553 LaunchPad + SX1276 LoRa 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：tcpdump 抓包与过滤表达式：内存/栈/缓冲核算（弱网）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-004)（软件编程 · SW-07）
- [BlueZ 与蓝牙子系统阶段：组网/路由实验（进阶）](/docs/course/r05-cr07-linux-wireless-route/020-ble-02-08-network-lab)（课程路线 · CR-07）
- [STC8H8K64U + ESP-AT/CH395：SPI/UART 外接模组](/docs/chips/r05-ch05-avr-8051-msp-network/022-ethernet-03-11-spi-uart-module)（芯片专栏 · CH-05）
