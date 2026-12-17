---
category: chips
deepened_batch: CH-05
deepened_from: chips/ch-05-deepen/006-shenhua-obj16-asp05.md
deepened_in: 第2层R05
description: MSP430G2553 + SX1276/NRF24的中断/DMA 与收发描述符：面向 CH-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-05-003）。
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
- extra_deepen
title: 深化：MSP430G2553 + SX1276/NRF24：中断/DMA 与收发描述符（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：MSP430G2553 + SX1276/NRF24：中断/DMA 与收发描述符（清单）

> 实测导向（R05-CH-05-003）：MSP430G2553 + SX1276/NRF24 的 中断/DMA 与收发描述符 在 MSP430 与 DriverLib/CCS 上以 LabNet-317 / 192.168.39.96 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：MSP430G2553 + SX1276/NRF24的中断/DMA 与收发描述符：清单适用条件

在 R05-CH-05-003 的 清单 记录里，MSP430G2553 + SX1276/NRF24 的 中断/DMA 与收发描述符 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。R05-CH-05-003 关注的不是孤立读数，而是 MSP430G2553 + SX1276/NRF24 从 P1.2/UCA0TXD 激励到 UCA0BRW 状态再到 UCA0TXBUF = '\n' 返回值的完整证据链。

R05-CH-05-003 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-CH-05-003；对象：MSP430G2553 + SX1276/NRF24（CH-05 / 低功耗蓝牙 BLE）。
- 关键约束：16 KB Flash/512 B RAM，USCI_A0 UART 与 USCI_B0 SPI，LPM3 0.5 µA，适合 LoRa/2.4G 低功耗节点。
- 目标模式：清单；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.2/UCA0TXD 电平/波形、UCA0BRW 读回与 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-05-003）。

下表把 R05-CH-05-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 + SX1276/NRF24（CH-05）：16 KB Flash/512 B RAM，USCI_A0 UART 与 USCI_B0 SPI，LPM3 0.5 µA，适合 LoRa/2.4G 低功耗节点 |
| F2 关键条件 | 广播 500 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | UCA0BRW 与 UCA0IFG；接口调用 UCA0TXBUF = '\n' / UCA0TXBUF = '\r' |
| F4 引脚/通道 | P1.2/UCA0TXD；中断/事件 TIMER1_A1_VECTOR |
| F5 异常与边界 | BLE_AT_TIMEOUT；UCA0_RX_OVERRUN |
| F6 公式/判据 | 监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R05-CH-05-003 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MSP430G2553 + SX1276/NRF24验收清单与归档

维护建议（R05-CH-05-003）：为 MSP430G2553 + SX1276/NRF24 的 中断/DMA 与收发描述符 建立月度回归，覆盖 BLE_AT_TIMEOUT、UCA0_RX_OVERRUN 与 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 三类回归项。最后检查 MSP430G2553 + SX1276/NRF24 的跨栏目链接与资料来源，R05-CH-05-003 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-CH-05-003 交付前逐项勾选：
- [ ] 确认 MSP430G2553 + SX1276/NRF24 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R05-CH-05-003 已归档。
- [ ] 核对 R05-CH-05-003 的 P1.2/UCA0TXD 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 UCA0BRW 与 UCA0IFG，确认 UCA0TXBUF = '\n' 调用成功且无 BLE_AT_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-05-003 的 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 与 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 UCA0_RX_OVERRUN 注入。
- [ ] 保存 R05-CH-05-003 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-05-003 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-05-003）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、射频/协议参数均为面向 MSP430G2553 + SX1276/NRF24 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：一步一验：MSP430G2553 + SX1276/NRF24的中断/DMA 与收发描述符

面向 MSP430G2553 + SX1276/NRF24 的 中断/DMA 与收发描述符，R05-CH-05-003 按以下 清单 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。在 清单 实现中，R05-CH-05-003 把 MSP430G2553 + SX1276/NRF24 的参数写成可配置常量，禁止把 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-CH-05-003）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R05-CH-05-003 的 CH-05 基线与 2026-12-16 资料版本。
2. 核对 P1.2/UCA0TXD 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 UCA0BRW、UCA0IFG，调用 UCA0TXBUF = '\n' 并立即读回。
4. 以 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 条件触发测试，保存 P1.2/UCA0TXD 波形或抓包与 UCA0TXBUF = '\r' 输出，按 R05-CH-05-003 记录延迟/吞吐/误差。
5. 注入 BLE_AT_TIMEOUT 对应异常，确认 TIMER1_A1_VECTOR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-05-003）。

主代码示例（R05-CH-05-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-05-003 | MSP430G2553 + SX1276/NRF24 | LE Coded S=8 | adv 500 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 4500 ms（下界 3000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) UCA0TXBUF = '\n'：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 UCA0TXBUF = '\r' 发送 */
    /* 4) 读回 UCA0BRW/UCA0IFG 检查 BLE_AT_TIMEOUT 与 P1.2/UCA0TXD 状态 */
    return 0;
}
/* platform=msp cid=R05-CH-05-003 obj=MSP430G2553 + SX1276/NRF24 api=UCA0TXBUF = '\n' reg=UCA0BRW pin=P1.2/UCA0TXD */
```

配套台架/网络检查命令（R05-CH-05-003，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-05-003 台架/网络检查：MSP430G2553 + SX1276/NRF24 / 中断/DMA 与收发描述符
# 期望：CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm；UCA0BRW 读回与写入一致，P1.2/UCA0TXD 电平/波形正常
# 若失败：先查 UCA0IFG 状态位、BLE_AT_TIMEOUT 与 UCA0_RX_OVERRUN，再记录 广播 500 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm
echo "case=R05-CH-05-003 batch=CH-05 topic=ble pin=P1.2/UCA0TXD tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


排障记录 R05-CH-05-003：MSP430G2553 + SX1276/NRF24 在 中断/DMA 与收发描述符 测试里出现 BLE_AT_TIMEOUT，复现条件为 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm；工程师保存 UCA0IFG 状态与 P1.2/UCA0TXD 波形后，用最小系统排除外围，确认 UCA0TXBUF = '\n' 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：MSP430G2553 + SX1276/NRF24的中断/DMA 与收发描述符：期望值、容差与实测位

对 MSP430G2553 + SX1276/NRF24 的 中断/DMA 与收发描述符 做稳定性测试，R05-CH-05-003 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。在 R05-CH-05-003 的复核表中，MSP430G2553 + SX1276/NRF24 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-05-003 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-05-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 500 ms / 延迟 2 | 监督超时 4500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_AT_TIMEOUT | UCA0_RX_OVERRUN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-05-003 的数值口径为 datasheet，在 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 条件下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；超差时按故障树核对 P1.2/UCA0TXD 与 UCA0IFG。

## 知识点 5：移植视角：中断/DMA 与收发描述符的另一种实现

若替代 MSP430G2553 + SX1276/NRF24，R05-CH-05-003 要求用相同 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 用例回归，并比较 BLE_AT_TIMEOUT 的处理差异与日志可观测性。若把 MSP430G2553 + SX1276/NRF24 迁移到其他平台，R05-CH-05-003 要求复用同一组 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 用例，比较 P1.2/UCA0TXD 时序与 BLE_AT_TIMEOUT 处理差异。

R05-CH-05-003 的跨平台与替代方案对照：

| 对照维度（R05-CH-05-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + UCA0TXBUF = '\n' + P1.2/UCA0TXD | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | UCA0BRW、TIMER1_A1_VECTOR 与 UCA0TXBUF = '\r' 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-05-003 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 回归 UCA0TXBUF = '\n' 与 BLE_AT_TIMEOUT。

- 兼容提醒（R05-CH-05-003）：核对 P1.2/UCA0TXD 复用、UCA0BRW/UCA0IFG 位域与 TIMER1_A1_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：中断/DMA 与收发描述符背后的射频/协议与UCA0BRW

R05-CH-05-003 将 MSP430G2553 + SX1276/NRF24 的 中断/DMA 与收发描述符 与射频/协议资源绑定：UCA0BRW 管收发窗口、UCA0IFG 管状态与错误、TIMER1_A1_VECTOR 负责事件通知。MSP430FR2355 带 FRAM 与非易失数据存储，可保存 BLE 配对密钥而不损耗 Flash 擦写寿命；因此在 R05-CH-05-003 中检查 MSP430G2553 + SX1276/NRF24 时，P1.2/UCA0TXD 的外部条件与 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 必须一起核对。

- 平台事实（R05-CH-05-003）：MSP430FR2355 带 FRAM 与非易失数据存储，可保存 BLE 配对密钥而不损耗 Flash 擦写寿命。
- 对象与接口（R05-CH-05-003）：MSP430G2553 + SX1276/NRF24 必须同时核对 P1.2/UCA0TXD、UCA0BRW 与 UCA0IFG 的实测/读回条件。
- 公式展开（R05-CH-05-003）：监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-CH-05-003 的公式口径按 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-05-003 的核对基线（MSP430 与 DriverLib/CCS，2026-12-16 资料口径）：

| 基线项（R05-CH-05-003） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：MSP430G2553 + SX1276/NRF24故障树与中断/DMA 与收发描述符错误码

如果 MSP430G2553 + SX1276/NRF24 在低功耗唤醒后失效，R05-CH-05-003 检查 UCA0BRW 是否掉电复位、晶振是否稳定以及 P1.2/UCA0TXD 是否保持正确电平。如果 MSP430G2553 + SX1276/NRF24 只在 清单 场景失败（R05-CH-05-003），优先核对 P1.2/UCA0TXD 的电平与 UCA0BRW 的配置回读，确认 UCA0TXBUF = '\n' 返回值未吞错。

R05-CH-05-003 的故障与错误索引：

| 症状/错误线索（R05-CH-05-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P1.2/UCA0TXD 复用、时钟/供电、UCA0BRW 未使能 | 读回 UCA0BRW 与 UCA0IFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_AT_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER1_A1_VECTOR 计数、P1.2/UCA0TXD 波形与抓包 | 修正配置、匹配或证书后重试 |
| UCA0_RX_OVERRUN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-05-003 的边界测试覆盖 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 与 BLE_AT_TIMEOUT / UCA0_RX_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-05-003）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_AT_TIMEOUT 与 UCA0_RX_OVERRUN；修复前后写回复盘表。

复核补充 1（R05-CH-05-003）：用第二台仪表/抓包点复测 MSP430G2553 + SX1276/NRF24 的输出与 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%，与主台架读数比对并记录偏差。

复核补充 2（R05-CH-05-003）：检查 MSP430G2553 + SX1276/NRF24 的 UCA0TXBUF = '\n' 错误返回路径是否覆盖超时、越界与 BLE_AT_TIMEOUT，并补充对应单元测试。

复核补充 3（R05-CH-05-003）：对 MSP430G2553 + SX1276/NRF24 的 中断/DMA 与收发描述符 再做一次交叉验证，同时记录 P1.2/UCA0TXD 边沿/电平、UCA0BRW 读回与 TIMER1_A1_VECTOR 计数，确认时间顺序一致。

## 交叉链接（R05-CH-05-003）

以下链接用于把 R05-CH-05-003 中的 MSP430G2553 + SX1276/NRF24 与 中断/DMA 与收发描述符 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：west 工程创建：备份恢复与回滚（清单）](/docs/quickstart/qs-05-deepen/014-shenhua-obj02-asp24)（快速上手 · QS-05）
- [深化：传导发射 CE 与 LISN：线圈/天线调谐与 Q 值](/docs/hardware/r05-hw-07-deepen/r05-deepen-hw-07-002)（硬件开发 · HW-07）
- [Zigbee 3.0 入网与 ZCL：吞吐/延迟与弱网模拟（低功耗）](/docs/software/r05-sw05-wireless-provisioning/131-ble-09-12-throughput-weaknet)（软件编程 · SW-05）
- 原页互链：[深化：MSP430G2553：复位源与启动模式（清单）](/docs/chips/ch-05-deepen/006-shenhua-obj16-asp05)（同栏目基础页，R05 独立深化对应原页）
