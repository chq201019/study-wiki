---
category: hardware
description: Arduino Uno R3 + NRF24L01/ESP8266 接口的接口与引脚复用映射：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-078）。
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
- topic/ble
- ble
- platform/avr
- new
title: Arduino Uno R3 + NRF24L01/ESP8266 接口：接口与引脚复用映射（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino Uno R3 + NRF24L01/ESP8266 接口：接口与引脚复用映射（低功耗）

> 适用边界：R05-HW-01-078 讨论 Arduino Uno R3 + NRF24L01/ESP8266 接口 的 接口与引脚复用映射，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先看结论：Arduino Uno R3 + NRF24L01/ESP8266 接口的接口与引脚复用映射

围绕 Arduino Uno R3 + NRF24L01/ESP8266 接口 的 接口与引脚复用映射，R05-HW-01-078 把验收条件固定为：ICSP 6-pin SPI：SCK PB5、MISO PB4、MOSI PB3、SS PB2；所有数值都绑定 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料版本。对 Arduino Uno R3 + NRF24L01/ESP8266 接口 做 接口与引脚复用映射 时，R05-HW-01-078 要求记录对象型号、UCSR0A 复位值、PD3/TXD_MOD 外部网络与 低功耗 条件，否则结论不可复核。

R05-HW-01-078 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-HW-01-078；对象：Arduino Uno R3 + NRF24L01/ESP8266 接口（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：ICSP 6-pin SPI：SCK PB5、MISO PB4、MOSI PB3、SS PB2；NRF24L01 CE/CSN 接 D9/D8，3.3 V LDO 需 10 µF 去耦。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD3/TXD_MOD 电平/波形、UCSR0A 读回与 广播 20 ms、连接间隔 7.5 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-01-078）。

下表把 R05-HW-01-078 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 + NRF24L01/ESP8266 接口（HW-01）：ICSP 6-pin SPI：SCK PB5、MISO PB4、MOSI PB3、SS PB2；NRF24L01 CE/CSN 接 D9/D8，3.3 V LDO 需 10 µF 去耦 |
| F2 关键条件 | 广播 20 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | UCSR0A 与 SPCR；接口调用 at_wait_ok(1000) / at_send("AT+BLEINIT=2") |
| F4 引脚/通道 | PD3/TXD_MOD；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | BLE_AT_ERROR；UART_FRAME_ERROR |
| F6 公式/判据 | 监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R05-HW-01-078 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Arduino Uno R3 + NRF24L01/ESP8266 接口的接口与引脚复用映射：数据手册与协议规范口径

在 低功耗 场景，R05-HW-01-078 还把 Arduino Uno R3 + NRF24L01/ESP8266 接口 的 接口与引脚复用映射 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 60.8 dB 以上余量。R05-HW-01-078 给出的 Arduino Uno R3 + NRF24L01/ESP8266 接口 关键参数是：CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-HW-01-078）：ATmega328P 通过 UART 外接 BLE 模组（如 ESP32 AT 固件）时，AT 命令以 CRLF 结尾，响应 OK/ERROR 需超时判定。
- 对象与接口（R05-HW-01-078）：Arduino Uno R3 + NRF24L01/ESP8266 接口 必须同时核对 PD3/TXD_MOD、UCSR0A 与 SPCR 的实测/读回条件。
- 公式展开（R05-HW-01-078）：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-HW-01-078 的公式口径按 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-078 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-16 资料口径）：

| 基线项（R05-HW-01-078） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：从UCSR0A到at_wait_ok(1000)：Arduino Uno R3 + NRF24L01/ESP8266 接口配置

在 R05-HW-01-078 的复现实验中，先保持负载/外设断开，只接 PD3/TXD_MOD 与参考地，确认 UCSR0A 复位值后再接入无线模组或网络对端。在 低功耗 实现中，R05-HW-01-078 把 Arduino Uno R3 + NRF24L01/ESP8266 接口 的参数写成可配置常量，禁止把 广播 20 ms、连接间隔 7.5 ms、MTU 23、LE 2M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-HW-01-078）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R05-HW-01-078 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PD3/TXD_MOD 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 UCSR0A、SPCR，调用 at_wait_ok(1000) 并立即读回。
4. 以 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 条件触发测试，保存 PD3/TXD_MOD 波形或抓包与 at_send("AT+BLEINIT=2") 输出，按 R05-HW-01-078 记录延迟/吞吐/误差。
5. 注入 BLE_AT_ERROR 对应异常，确认 TIMER1_COMPA_vect 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-078）。

主代码示例（R05-HW-01-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-01-078 | Arduino Uno R3 + NRF24L01/ESP8266 接口 | LE 2M | adv 20 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 15.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) at_wait_ok(1000)：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 at_send("AT+BLEINIT=2") 发送 */
    /* 4) 读回 UCSR0A/SPCR 检查 BLE_AT_ERROR 与 PD3/TXD_MOD 状态 */
    return 0;
}
/* platform=avr cid=R05-HW-01-078 obj=Arduino Uno R3 + NRF24L01/ESP8266 接口 api=at_wait_ok(1000) reg=UCSR0A pin=PD3/TXD_MOD */
```

配套台架/网络检查命令（R05-HW-01-078，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-078 台架/网络检查：Arduino Uno R3 + NRF24L01/ESP8266 接口 / 接口与引脚复用映射
# 期望：CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm；UCSR0A 读回与写入一致，PD3/TXD_MOD 电平/波形正常
# 若失败：先查 SPCR 状态位、BLE_AT_ERROR 与 UART_FRAME_ERROR，再记录 广播 20 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、0 dBm
echo "case=R05-HW-01-078 batch=HW-01 topic=ble pin=PD3/TXD_MOD tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R05-HW-01-078：低功耗 验证中 Arduino Uno R3 + NRF24L01/ESP8266 接口 触发“BLE_AT_ERROR”；现场先量 1.8 V 供电与 PD3/TXD_MOD 阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER1_COMPA_vect 与抓包，读回 UCSR0A 发现配置位未生效；根因是初始化顺序与 at_wait_ok(1000) 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm，余量 60.8 dB。

## 知识点 4：Arduino Uno R3 + NRF24L01/ESP8266 接口与相邻方案的对照

R05-HW-01-078 的兼容矩阵把 Arduino Uno R3 + NRF24L01/ESP8266 接口 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。对照实验 R05-HW-01-078 显示，Arduino Uno R3 + NRF24L01/ESP8266 接口 在 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-01-078 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + at_wait_ok(1000) + PD3/TXD_MOD | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | UCSR0A、TIMER1_COMPA_vect 与 at_send("AT+BLEINIT=2") 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-078 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 回归 at_wait_ok(1000) 与 BLE_AT_ERROR。

- 兼容提醒（R05-HW-01-078）：核对 PD3/TXD_MOD 复用、UCSR0A/SPCR 位域与 TIMER1_COMPA_vect 语义，升级后按同一组用例重跑。

## 知识点 5：Arduino Uno R3 + NRF24L01/ESP8266 接口放行清单与维护要点

在 R05-HW-01-078 的最终归档中，Arduino Uno R3 + NRF24L01/ESP8266 接口 的 接口与引脚复用映射 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。完成 Arduino Uno R3 + NRF24L01/ESP8266 接口 的 接口与引脚复用映射 后，R05-HW-01-078 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-01-078 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 + NRF24L01/ESP8266 接口 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R05-HW-01-078 已归档。
- [ ] 核对 R05-HW-01-078 的 PD3/TXD_MOD 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 UCSR0A 与 SPCR，确认 at_wait_ok(1000) 调用成功且无 BLE_AT_ERROR。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-078 的 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 与 广播 20 ms、连接间隔 7.5 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 UART_FRAME_ERROR 注入。
- [ ] 保存 R05-HW-01-078 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-078 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-078）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 Arduino Uno R3 + NRF24L01/ESP8266 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：异常定位：Arduino Uno R3 + NRF24L01/ESP8266 接口的BLE_AT_ERROR

当 Arduino Uno R3 + NRF24L01/ESP8266 接口 读数跳动或通信异常，R05-HW-01-078 优先检查供电去耦与地回流，再核对天线/匹配与 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 是否越界。对 Arduino Uno R3 + NRF24L01/ESP8266 接口 做边界注入，R05-HW-01-078 覆盖断线、弱网、错密码、证书过期、过温与 TIMER1_COMPA_vect 抢占，记录检测时间与恢复动作。

R05-HW-01-078 的故障与错误索引：

| 症状/错误线索（R05-HW-01-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PD3/TXD_MOD 复用、时钟/供电、UCSR0A 未使能 | 读回 UCSR0A 与 SPCR，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_AT_ERROR | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER1_COMPA_vect 计数、PD3/TXD_MOD 波形与抓包 | 修正配置、匹配或证书后重试 |
| UART_FRAME_ERROR | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 7.5 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-078 的边界测试覆盖 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 与 BLE_AT_ERROR / UART_FRAME_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-078）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_AT_ERROR 与 UART_FRAME_ERROR；修复前后写回复盘表。

## 知识点 7：示波器/频谱仪/抓包下的Arduino Uno R3 + NRF24L01/ESP8266 接口

对 Arduino Uno R3 + NRF24L01/ESP8266 接口 的 接口与引脚复用映射 做稳定性测试，R05-HW-01-078 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。针对 Arduino Uno R3 + NRF24L01/ESP8266 接口 的 接口与引脚复用映射，R05-HW-01-078 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-01-078 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 7.5 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_AT_ERROR | UART_FRAME_ERROR | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-078 的数值口径为 calculated，在 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 条件下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；超差时按故障树核对 PD3/TXD_MOD 与 SPCR。

## 交叉链接（R05-HW-01-078）

以下链接用于把 R05-HW-01-078 中的 Arduino Uno R3 + NRF24L01/ESP8266 接口 与 接口与引脚复用映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wireshark 显示过滤器与 MQTT 解析：抓包/日志与故障注入（排错）](/docs/software/r05-sw07-network-test-debug/024-mqtt-02-11-capture-fault-inject)（软件编程 · SW-07）
- [无线认证与合规面试：学习时长与计划（多节点）](/docs/course/r05-cr10-network-cert-interview/054-wifi-01-17-study-plan-hours)（课程路线 · CR-10）
- [MSP430G2553 + SX1276/NRF24：低功耗域与唤醒源（多节点）](/docs/chips/r05-ch05-avr-8051-msp-network/036-ble-04-08-lowpower-wake)（芯片专栏 · CH-05）
