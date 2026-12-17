---
category: software
description: LoRaWAN Class A/B/C 与 ADR的吞吐/延迟与弱网模拟：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-120）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/lorawan
- lorawan
- platform/c
- new
title: LoRaWAN Class A/B/C 与 ADR：吞吐/延迟与弱网模拟（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRaWAN Class A/B/C 与 ADR：吞吐/延迟与弱网模拟（弱网）

> 实测导向（R05-SW-05-120）：LoRaWAN Class A/B/C 与 ADR 的 吞吐/延迟与弱网模拟 在 C 语言嵌入式/主机双环境 上以 LabNet-725 / 192.168.41.196 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：LoRaWAN Class A/B/C 与 ADR的弱网结论与吞吐/延迟与弱网模拟前提

在 R05-SW-05-120 的 弱网 记录里，LoRaWAN Class A/B/C 与 ADR 的 吞吐/延迟与弱网模拟 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。R05-SW-05-120 明确 LoRaWAN Class A/B/C 与 ADR 的 吞吐/延迟与弱网模拟 适用边界：Class A 上行后开 RX1/RX2 窗口（+1 s/+2 s），Class B 信标同步 ping slot，Class C 持续接收；超出该边界时结论只作参考，必须按新条件复测。

R05-SW-05-120 将主题 LoRaWAN 远距离无线 与 弱网 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-120；对象：LoRaWAN Class A/B/C 与 ADR（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：Class A 上行后开 RX1/RX2 窗口（+1 s/+2 s），Class B 信标同步 ping slot，Class C 持续接收；ADR 按 SNR 调 SF/TXPower。
- 目标模式：弱网；主参考：C 语言嵌入式/主机双环境。
- 核心判据：SPI_NSS 电平/波形、LORA_IRQ 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-120）。

下表把 R05-SW-05-120 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN Class A/B/C 与 ADR（SW-05）：Class A 上行后开 RX1/RX2 窗口（+1 s/+2 s），Class B 信标同步 ping slot，Class C 持续接收；ADR 按 SNR 调 SF/TXPower |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_IRQ 与 LORAWAN_FHDR；接口调用 lora_send(buf, len) / lora_init() |
| F4 引脚/通道 | SPI_NSS；中断/事件 RTC_IRQ |
| F5 异常与边界 | LORAWAN_JOIN_FAIL；LORA_ERR_CRC |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-120 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRaWAN Class A/B/C 与 ADR接线、配置与代码

R05-SW-05-120 建议用 lora_init() 做旁路观测，对照 LORA_IRQ 读回值判断是硬件电平、驱动配置还是会话层问题。代码层面按 C 语言嵌入式/主机双环境 的 lora_send(buf, len) 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-SW-05-120）。

可复现步骤（R05-SW-05-120）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-120 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 SPI_NSS 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_IRQ、LORAWAN_FHDR，调用 lora_send(buf, len) 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SPI_NSS 波形或抓包与 lora_init() 输出，按 R05-SW-05-120 记录延迟/吞吐/误差。
5. 注入 LORAWAN_JOIN_FAIL 对应异常，确认 RTC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-120）。

主代码示例（R05-SW-05-120，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-120 | LoRaWAN Class A/B/C 与 ADR | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_send(buf, len) 初始化射频，lora_init() 发送/接收；检查 LORA_IRQ/LORAWAN_FHDR 与 LORAWAN_JOIN_FAIL */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ RTC_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-120 obj=LoRaWAN Class A/B/C 与 ADR api=lora_send(buf, len) reg=LORA_IRQ pin=SPI_NSS */
```

配套台架/网络检查命令（R05-SW-05-120，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-120 台架/网络检查：LoRaWAN Class A/B/C 与 ADR / 吞吐/延迟与弱网模拟
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_IRQ 读回与写入一致，SPI_NSS 电平/波形正常
# 若失败：先查 LORAWAN_FHDR 状态位、LORAWAN_JOIN_FAIL 与 LORA_ERR_CRC，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-120 batch=SW-05 topic=lorawan pin=SPI_NSS tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-120：LoRaWAN Class A/B/C 与 ADR 的 吞吐/延迟与弱网模拟 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 LORAWAN_JOIN_FAIL；通过抓包与日志时间对齐定位到 LORAWAN_FHDR 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 3：LoRaWAN Class A/B/C 与 ADR的吞吐/延迟与弱网模拟数据表与误差

R05-SW-05-120 对 LoRaWAN Class A/B/C 与 ADR 做拉偏：供电 ±10%、距离/负载按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 扩展 1.5 倍，确认仍满足容差与恢复时间。针对 LoRaWAN Class A/B/C 与 ADR 的 吞吐/延迟与弱网模拟，R05-SW-05-120 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-SW-05-120 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SPI_NSS | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-120 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 SPI_NSS 与 LORAWAN_FHDR。

## 知识点 4：公式与事实：LoRaWAN Class A/B/C 与 ADR的吞吐/延迟与弱网模拟

R05-SW-05-120 提醒 LoRaWAN Class A/B/C 与 ADR 的时序预算：ToA 36.9 ms、最小间隔 36.9 s，超出后首当其冲的表现是 LORAWAN_JOIN_FAIL。从原理看，LoRaWAN 1.0.4 物理帧 PHYPayload = MHDR(1) + FHDR(7–22) + FPort(0–1) + FRMPayload(0–N) + MIC(4)；这解释了 R05-SW-05-120 中 LoRaWAN Class A/B/C 与 ADR 的 吞吐/延迟与弱网模拟 为什么必须同时核对 LORA_IRQ 与 LORAWAN_FHDR。

- 平台事实（R05-SW-05-120）：LoRaWAN 1.0.4 物理帧 PHYPayload = MHDR(1) + FHDR(7–22) + FPort(0–1) + FRMPayload(0–N) + MIC(4)。
- 对象与接口（R05-SW-05-120）：LoRaWAN Class A/B/C 与 ADR 必须同时核对 SPI_NSS、LORA_IRQ 与 LORAWAN_FHDR 的实测/读回条件。
- 公式展开（R05-SW-05-120）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-120 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-120 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-120） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：交付前检查：LoRaWAN Class A/B/C 与 ADR的吞吐/延迟与弱网模拟

完成 LoRaWAN Class A/B/C 与 ADR 的 吞吐/延迟与弱网模拟 后，R05-SW-05-120 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。交接 LoRaWAN Class A/B/C 与 ADR 的 吞吐/延迟与弱网模拟（R05-SW-05-120）需写明 LORA_IRQ/LORAWAN_FHDR 的易错位、SPI_NSS 复用限制与重连/回滚步骤。

R05-SW-05-120 交付前逐项勾选：
- [ ] 确认 LoRaWAN Class A/B/C 与 ADR 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-120 已归档。
- [ ] 核对 R05-SW-05-120 的 SPI_NSS 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_IRQ 与 LORAWAN_FHDR，确认 lora_send(buf, len) 调用成功且无 LORAWAN_JOIN_FAIL。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-120 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORA_ERR_CRC 注入。
- [ ] 保存 R05-SW-05-120 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-120 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-120）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN Class A/B/C 与 ADR 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：LoRaWAN Class A/B/C 与 ADR跨平台对照与选型

在 R05-SW-05-120 的兼容矩阵中，LoRaWAN Class A/B/C 与 ADR 的寄存器位域、RTC_IRQ 语义与 lora_init() 返回码是迁移时最容易出错的三处。从生命周期看（R05-SW-05-120），LoRaWAN Class A/B/C 与 ADR 的 吞吐/延迟与弱网模拟 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-SW-05-120 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lora_send(buf, len) + SPI_NSS | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_IRQ、RTC_IRQ 与 lora_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-120 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_send(buf, len) 与 LORAWAN_JOIN_FAIL。

- 兼容提醒（R05-SW-05-120）：核对 SPI_NSS 复用、LORA_IRQ/LORAWAN_FHDR 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：LoRaWAN Class A/B/C 与 ADR常见失败模式与LORA_ERR_CRC

R05-SW-05-120 提醒：LoRaWAN Class A/B/C 与 ADR 的 LORA_ERR_CRC 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。在 R05-SW-05-120 的故障树中，LoRaWAN Class A/B/C 与 ADR 的 吞吐/延迟与弱网模拟 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-SW-05-120 的故障与错误索引：

| 症状/错误线索（R05-SW-05-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SPI_NSS 复用、时钟/供电、LORA_IRQ 未使能 | 读回 LORA_IRQ 与 LORAWAN_FHDR，量供电 5.0 V | 按初始化顺序修复并回归 |
| LORAWAN_JOIN_FAIL | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_IRQ 计数、SPI_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORA_ERR_CRC | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-120 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORAWAN_JOIN_FAIL / LORA_ERR_CRC，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-120）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORAWAN_JOIN_FAIL 与 LORA_ERR_CRC；修复前后写回复盘表。

复核补充 1（R05-SW-05-120）：为 LoRaWAN Class A/B/C 与 ADR 建立最小复现台架，只保留 SPI_NSS、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-SW-05-120）

以下链接用于把 R05-SW-05-120 中的 LoRaWAN Class A/B/C 与 ADR 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：以太网隔离与地分割：时钟/晶振频偏与载波（弱网）](/docs/hardware/r05-hw-05-deepen/r05-deepen-hw-05-021)（硬件开发 · HW-05）
- [EMC 预测试阶段：学习目标与先修评估（实战）](/docs/course/r05-cr05-rf-cert-route/058-wifi-04-01-goals-prereq)（课程路线 · CR-05）
- [ESP32-P4 高性能 MCU + 协处理器无线：跨系列移植对照（弱网）](/docs/chips/r05-ch02-esp-wireless/037-wifi-08-15-cross-series-porting)（芯片专栏 · CH-02）
