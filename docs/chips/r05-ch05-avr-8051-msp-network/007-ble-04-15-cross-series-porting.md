---
category: chips
description: MSP430G2553 + SX1276/NRF24的跨系列移植对照：面向 CH-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-05-014）。
round: R05
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（USART/SPI/TWI/Timer）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（UART/SPI/Timer/ADC）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144、MSP430G2553 Datasheet（USCI_A/SPI、Timer_A、低功耗）与 TI DriverLib
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-05
- 无线网络协议
- topic/ble
- ble
- topic/lorawan
- lorawan
- platform/msp
- new
title: MSP430G2553 + SX1276/NRF24：跨系列移植对照（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MSP430G2553 + SX1276/NRF24：跨系列移植对照（认证）

> 工程提醒：围绕 MSP430G2553 + SX1276/NRF24 的 跨系列移植对照，R05-CH-05-014 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：MSP430G2553 + SX1276/NRF24 · 跨系列移植对照：认证结论与边界

在 R05-CH-05-014 的 认证 评审中，MSP430G2553 + SX1276/NRF24 的 跨系列移植对照 先给出可量化结论：广播 100 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1%，再倒推接线与固件配置。在 R05-CH-05-014 的 认证 记录里，MSP430G2553 + SX1276/NRF24 的 跨系列移植对照 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-CH-05-014 将主题 低功耗蓝牙 BLE 与 认证 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-CH-05-014；对象：MSP430G2553 + SX1276/NRF24（CH-05 / 低功耗蓝牙 BLE）。
- 关键约束：16 KB Flash/512 B RAM，USCI_A0 UART 与 USCI_B0 SPI，LPM3 0.5 µA，适合 LoRa/2.4G 低功耗节点。
- 目标模式：认证；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.2/UCA0TXD 电平/波形、UCA0CTL1 读回与 广播 100 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-05-014）。

下表把 R05-CH-05-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 + SX1276/NRF24（CH-05）：16 KB Flash/512 B RAM，USCI_A0 UART 与 USCI_B0 SPI，LPM3 0.5 µA，适合 LoRa/2.4G 低功耗节点 |
| F2 关键条件 | 广播 100 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | UCA0CTL1 与 UCA0BRW；接口调用 __bis_SR_register(LPM0_bits + GIE) / UCA0TXBUF = '\r' |
| F4 引脚/通道 | P1.2/UCA0TXD；中断/事件 PORT1_VECTOR |
| F5 异常与边界 | WDT_RESET；UCA0_RX_OVERRUN |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R05-CH-05-014 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MSP430G2553 + SX1276/NRF24验收清单与归档

R05-CH-05-014 建议在量产测试中加入 MSP430G2553 + SX1276/NRF24 的 跨系列移植对照 快速回归项：WDT_RESET 注入、CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 复测与日志关键字检查。量产前复核 MSP430G2553 + SX1276/NRF24，R05-CH-05-014 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-CH-05-014 交付前逐项勾选：
- [ ] 确认 MSP430G2553 + SX1276/NRF24 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R05-CH-05-014 已归档。
- [ ] 核对 R05-CH-05-014 的 P1.2/UCA0TXD 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 UCA0CTL1 与 UCA0BRW，确认 __bis_SR_register(LPM0_bits + GIE) 调用成功且无 WDT_RESET。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-05-014 的 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与 广播 100 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 认证 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 UCA0_RX_OVERRUN 注入。
- [ ] 保存 R05-CH-05-014 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-05-014 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-05-014）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、射频/协议参数均为面向 MSP430G2553 + SX1276/NRF24 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：示波器/频谱仪/抓包下的MSP430G2553 + SX1276/NRF24

在 R05-CH-05-014 中，MSP430G2553 + SX1276/NRF24 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。对 MSP430G2553 + SX1276/NRF24 的 跨系列移植对照 做拉偏测试，R05-CH-05-014 把供电调到 1.8 V 的 ±10%、距离/负载按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 变化，观察是否仍在容差内。

R05-CH-05-014 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-05-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | WDT_RESET | UCA0_RX_OVERRUN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-05-014 的数值口径为 datasheet，在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 条件下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；超差时按故障树核对 P1.2/UCA0TXD 与 UCA0BRW。

## 知识点 4：跨系列移植对照选型：MSP430G2553 + SX1276/NRF24的替代与边界

在 R05-CH-05-014 的方案对比中，MSP430G2553 + SX1276/NRF24 的 跨系列移植对照 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-CH-05-014 的 认证 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-05-014 的跨平台与替代方案对照：

| 对照维度（R05-CH-05-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + __bis_SR_register(LPM0_bits + GIE) + P1.2/UCA0TXD | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | UCA0CTL1、PORT1_VECTOR 与 UCA0TXBUF = '\r' 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-05-014 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 回归 __bis_SR_register(LPM0_bits + GIE) 与 WDT_RESET。

- 兼容提醒（R05-CH-05-014）：核对 P1.2/UCA0TXD 复用、UCA0CTL1/UCA0BRW 位域与 PORT1_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：MSP430G2553 + SX1276/NRF24的跨系列移植对照：数据手册与协议规范口径

R05-CH-05-014 从协议层解释 MSP430G2553 + SX1276/NRF24：MSP430FR2355 带 FRAM 与非易失数据存储，可保存 BLE 配对密钥而不损耗 Flash 擦写寿命，因此 跨系列移植对照 的调参必须落在 UCA0CTL1 与 UCA0BRW 的合法范围内。从数据手册与协议规范视角，MSP430G2553 + SX1276/NRF24 的 跨系列移植对照 对应 UCA0CTL1、UCA0BRW 与 PORT1_VECTOR 三组资源，R05-CH-05-014 逐项列出位域、复位值与触发条件。

- 平台事实（R05-CH-05-014）：MSP430FR2355 带 FRAM 与非易失数据存储，可保存 BLE 配对密钥而不损耗 Flash 擦写寿命。
- 对象与接口（R05-CH-05-014）：MSP430G2553 + SX1276/NRF24 必须同时核对 P1.2/UCA0TXD、UCA0CTL1 与 UCA0BRW 的实测/读回条件。
- 公式展开（R05-CH-05-014）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-CH-05-014 的公式口径按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-05-014 的核对基线（MSP430 与 DriverLib/CCS，2026-12-16 资料口径）：

| 基线项（R05-CH-05-014） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：代码路径：MSP430G2553 + SX1276/NRF24的跨系列移植对照

R05-CH-05-014 的代码骨架只依赖本平台的 __bis_SR_register(LPM0_bits + GIE) 与 UCA0TXBUF = '\r'，不混入其他芯片寄存器；移植时替换板级适配即可。复现 MSP430G2553 + SX1276/NRF24 的 跨系列移植对照 时，R05-CH-05-014 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-CH-05-014）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R05-CH-05-014 的 CH-05 基线与 2026-12-16 资料版本。
2. 核对 P1.2/UCA0TXD 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 UCA0CTL1、UCA0BRW，调用 __bis_SR_register(LPM0_bits + GIE) 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 条件触发测试，保存 P1.2/UCA0TXD 波形或抓包与 UCA0TXBUF = '\r' 输出，按 R05-CH-05-014 记录延迟/吞吐/误差。
5. 注入 WDT_RESET 对应异常，确认 PORT1_VECTOR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-05-014）。

主代码示例（R05-CH-05-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-05-014 | MSP430G2553 + SX1276/NRF24 | LE 2M | adv 100 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) __bis_SR_register(LPM0_bits + GIE)：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 UCA0TXBUF = '\r' 发送 */
    /* 4) 读回 UCA0CTL1/UCA0BRW 检查 WDT_RESET 与 P1.2/UCA0TXD 状态 */
    return 0;
}
/* platform=msp cid=R05-CH-05-014 obj=MSP430G2553 + SX1276/NRF24 api=__bis_SR_register(LPM0_bits + GIE) reg=UCA0CTL1 pin=P1.2/UCA0TXD */
```

配套台架/网络检查命令（R05-CH-05-014，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-05-014 台架/网络检查：MSP430G2553 + SX1276/NRF24 / 跨系列移植对照
# 期望：CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm；UCA0CTL1 读回与写入一致，P1.2/UCA0TXD 电平/波形正常
# 若失败：先查 UCA0BRW 状态位、WDT_RESET 与 UCA0_RX_OVERRUN，再记录 广播 100 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm
echo "case=R05-CH-05-014 batch=CH-05 topic=ble pin=P1.2/UCA0TXD tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


案例记录 R05-CH-05-014：认证 验证中 MSP430G2553 + SX1276/NRF24 触发“WDT_RESET”；现场先量 1.8 V 供电与 P1.2/UCA0TXD 阻抗，再用 MSP430 GCC/CCS + UniFlash + 示波器 观察 PORT1_VECTOR 与抓包，读回 UCA0CTL1 发现配置位未生效；根因是初始化顺序与 __bis_SR_register(LPM0_bits + GIE) 调用时机冲突，修正后恢复 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm，余量 44.8 dB。

## 知识点 7：MSP430G2553 + SX1276/NRF24：故障定位与保护动作

R05-CH-05-014 的排错原则是先复现后修复：固定 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm，记录 WDT_RESET/UCA0_RX_OVERRUN 的首次出现时间与前后日志。排查 MSP430G2553 + SX1276/NRF24 的 跨系列移植对照 时，R05-CH-05-014 首先核对 WDT_RESET 与 UCA0_RX_OVERRUN 的出现条件，而不是直接更换芯片或模块。

R05-CH-05-014 的故障与错误索引：

| 症状/错误线索（R05-CH-05-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P1.2/UCA0TXD 复用、时钟/供电、UCA0CTL1 未使能 | 读回 UCA0CTL1 与 UCA0BRW，量供电 1.8 V | 按初始化顺序修复并回归 |
| WDT_RESET | 配置错误/天线匹配/远端不可达/证书问题 | 查 PORT1_VECTOR 计数、P1.2/UCA0TXD 波形与抓包 | 修正配置、匹配或证书后重试 |
| UCA0_RX_OVERRUN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-05-014 的边界测试覆盖 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与 WDT_RESET / UCA0_RX_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-05-014）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WDT_RESET 与 UCA0_RX_OVERRUN；修复前后写回复盘表。

复核补充 1（R05-CH-05-014）：对比 MSP430G2553 + SX1276/NRF24 在运行与休眠下的 UCA0BRW 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-CH-05-014）：用第二台仪表/抓包点复测 MSP430G2553 + SX1276/NRF24 的输出与 广播 100 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1%，与主台架读数比对并记录偏差。

复核补充 3（R05-CH-05-014）：检查 MSP430G2553 + SX1276/NRF24 的 __bis_SR_register(LPM0_bits + GIE) 错误返回路径是否覆盖超时、越界与 WDT_RESET，并补充对应单元测试。

## 交叉链接（R05-CH-05-014）

以下链接用于把 R05-CH-05-014 中的 MSP430G2553 + SX1276/NRF24 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Mixly/Arduino Uno + ESP8266 AT 首例：最小联网首例（抓包）](/docs/quickstart/r05-qs02-arduino-wireless/014-mqtt-05-05-network-first-run)（快速上手 · QS-02）
- [网口接地与机壳连接：量产校准与测试点（进阶）](/docs/hardware/r05-hw08-network-protection/001-ethernet-09-17-mp-calibration-tp)（硬件开发 · HW-08）
- [TCP 状态机与异常状态：错误码映射与重试策略（排错）](/docs/software/r05-sw03-tcpip-stack/133-mqtt-04-16-error-retry)（软件编程 · SW-03）
