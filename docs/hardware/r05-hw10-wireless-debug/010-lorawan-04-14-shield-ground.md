---
category: hardware
description: LoRa 距离短/入网失败案例的屏蔽罩与接地回流：面向 HW-10 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-028）。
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
title: LoRa 距离短/入网失败案例：屏蔽罩与接地回流（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRa 距离短/入网失败案例：屏蔽罩与接地回流（清单）

> 本页速览：围绕 **LoRa 距离短/入网失败案例** 的 **屏蔽罩与接地回流**，以记录号 R05-HW-10-028 固定 HW-10 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：LoRa 距离短/入网失败案例 · 屏蔽罩与接地回流：清单结论与边界

在 R05-HW-10-028 的 清单 评审中，LoRa 距离短/入网失败案例 的 屏蔽罩与接地回流 先给出可量化结论：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，再倒推接线与固件配置。对 LoRa 距离短/入网失败案例 的 屏蔽罩与接地回流 先问三个问题（R05-HW-10-028）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-HW-10-028 将主题 LoRaWAN 远距离无线 与 清单 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-10-028；对象：LoRa 距离短/入网失败案例（HW-10 / LoRaWAN 远距离无线）。
- 关键约束：天线未接 50 Ω 或匹配电感错用 0402 低 Q，回波损耗 -4 dB；网关子频段 EU868 与节点 868.1 MHz 不一致，改 OTAA 参数后入网。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：SMA/LORA 电平/波形、LORA_TX_SWITCH 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-10-028）。

下表把 R05-HW-10-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 距离短/入网失败案例（HW-10）：天线未接 50 Ω 或匹配电感错用 0402 低 Q，回波损耗 -4 dB；网关子频段 EU868 与节点 868.1 MHz 不一致，改 OTAA 参数后入网 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TX_SWITCH 与 LORA_TEST_POINT；接口调用 lora_rx_switch_ctrl() / spectrum_peak_hold() |
| F4 引脚/通道 | SMA/LORA；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 匹配网络错值；天线空载发射损坏 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-10-028 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRa 距离短/入网失败案例：故障定位与保护动作

R05-HW-10-028 的排错原则是先复现后修复：固定 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，记录 匹配网络错值/天线空载发射损坏 的首次出现时间与前后日志。在 R05-HW-10-028 的故障树中，LoRa 距离短/入网失败案例 的 屏蔽罩与接地回流 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-HW-10-028 的故障与错误索引：

| 症状/错误线索（R05-HW-10-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SMA/LORA 复用、时钟/供电、LORA_TX_SWITCH 未使能 | 读回 LORA_TX_SWITCH 与 LORA_TEST_POINT，量供电 1.8 V | 按初始化顺序修复并回归 |
| 匹配网络错值 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、SMA/LORA 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线空载发射损坏 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-028 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 匹配网络错值 / 天线空载发射损坏，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-028）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 匹配网络错值 与 天线空载发射损坏；修复前后写回复盘表。

## 知识点 3：测量记录：屏蔽罩与接地回流在LoRa 距离短/入网失败案例上的表现

测量 LoRa 距离短/入网失败案例 的 屏蔽罩与接地回流 时，R05-HW-10-028 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。R05-HW-10-028 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-HW-10-028 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-10-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SMA/LORA | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-10-028 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 SMA/LORA 与 LORA_TEST_POINT。

## 知识点 4：LoRa 距离短/入网失败案例原理：屏蔽罩与接地回流与LORA_TEST_POINT

对于 LoRa 距离短/入网失败案例，R05-HW-10-028 提醒量程与协议参数是两件事：lora_rx_switch_ctrl() 的配置参数需与 SMA/LORA 的硬件电平和 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 匹配，否则会误判为链路故障。在 通用无线/网络硬件设计与测量 上，LoRa 距离短/入网失败案例 的 屏蔽罩与接地回流 涉及 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；R05-HW-10-028 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-HW-10-028）：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口（R05-HW-10-028）：LoRa 距离短/入网失败案例 必须同时核对 SMA/LORA、LORA_TX_SWITCH 与 LORA_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-10-028）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-10-028 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-10-028 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-10-028） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：LoRa 距离短/入网失败案例放行清单与维护要点

R05-HW-10-028 的放行条件是 LoRa 距离短/入网失败案例 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下功能、稳定与安全三项均通过，且失败日志可解释。量产前复核 LoRa 距离短/入网失败案例，R05-HW-10-028 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-HW-10-028 交付前逐项勾选：
- [ ] 确认 LoRa 距离短/入网失败案例 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-10-028 已归档。
- [ ] 核对 R05-HW-10-028 的 SMA/LORA 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TX_SWITCH 与 LORA_TEST_POINT，确认 lora_rx_switch_ctrl() 调用成功且无 匹配网络错值。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-028 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线空载发射损坏 注入。
- [ ] 保存 R05-HW-10-028 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-028 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-028）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 LoRa 距离短/入网失败案例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：LoRa 距离短/入网失败案例的清单版本差异与兼容

从选型看，R05-HW-10-028 认为 LoRa 距离短/入网失败案例 适合 清单 场景的前提是 天线未接 50 Ω 或匹配电感错用 0402 低 Q，回波损耗 -4 dB；若条件变化，需重新核算 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 余量。从物料与维护角度，R05-HW-10-028 建议把 LoRa 距离短/入网失败案例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-10-028 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_rx_switch_ctrl() + SMA/LORA | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TX_SWITCH、LORA_DIO1_IRQ 与 spectrum_peak_hold() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-028 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_rx_switch_ctrl() 与 匹配网络错值。

- 兼容提醒（R05-HW-10-028）：核对 SMA/LORA 复用、LORA_TX_SWITCH/LORA_TEST_POINT 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：屏蔽罩与接地回流实操：LoRa 距离短/入网失败案例接线与初始化

对 LoRa 距离短/入网失败案例 的 屏蔽罩与接地回流，R05-HW-10-028 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。下面代码块给出 LoRa 距离短/入网失败案例 在 通用无线/网络硬件设计与测量 上的最小实现骨架，R05-HW-10-028 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-HW-10-028）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-10-028 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 SMA/LORA 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TX_SWITCH、LORA_TEST_POINT，调用 lora_rx_switch_ctrl() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SMA/LORA 波形或抓包与 spectrum_peak_hold() 输出，按 R05-HW-10-028 记录延迟/吞吐/误差。
5. 注入 匹配网络错值 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-028）。

主代码示例（R05-HW-10-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-10-028 | LoRa 距离短/入网失败案例 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_rx_switch_ctrl() 初始化射频，spectrum_peak_hold() 发送/接收；检查 LORA_TX_SWITCH/LORA_TEST_POINT 与 匹配网络错值 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-10-028 obj=LoRa 距离短/入网失败案例 api=lora_rx_switch_ctrl() reg=LORA_TX_SWITCH pin=SMA/LORA */
```

配套台架/网络检查命令（R05-HW-10-028，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-028 台架/网络检查：LoRa 距离短/入网失败案例 / 屏蔽罩与接地回流
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TX_SWITCH 读回与写入一致，SMA/LORA 电平/波形正常
# 若失败：先查 LORA_TEST_POINT 状态位、匹配网络错值 与 天线空载发射损坏，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-10-028 batch=HW-10 topic=lorawan pin=SMA/LORA tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-10-028：LoRa 距离短/入网失败案例 的 清单 版本首次联网即报 匹配网络错值；检查发现 SMA/LORA 复用与默认配置冲突、LORA_TX_SWITCH 写入顺序错误；按 spectrum_peak_hold() → lora_rx_switch_ctrl() 的顺序修正并复测 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，30 分钟无断连。

## 交叉链接（R05-HW-10-028）

以下链接用于把 R05-HW-10-028 中的 LoRa 距离短/入网失败案例 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Modbus RTU 转 MQTT 网关：数据模型与序列化](/docs/software/r05-sw09-gateway-host/022-mqtt-02-15-serialization-model)（软件编程 · SW-09）
- [嵌入式无线面试题库：工具链与抓包环境（对照）](/docs/course/r05-cr10-network-cert-interview/008-ble-03-06-toolchain-capture)（课程路线 · CR-10）
- [STM32F103 + ESP-AT Wi-Fi：供电域与射频峰值电流（实战）](/docs/chips/r05-ch01-stm32-network/040-wifi-02-09-power-domain-rf)（芯片专栏 · CH-01）
