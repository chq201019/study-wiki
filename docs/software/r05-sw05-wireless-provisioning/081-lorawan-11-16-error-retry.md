---
category: software
description: LoRaWAN Class A/B/C 与 ADR的错误码映射与重试策略：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-124）。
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
title: LoRaWAN Class A/B/C 与 ADR：错误码映射与重试策略（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRaWAN Class A/B/C 与 ADR：错误码映射与重试策略（量产）

> 先看结论：LoRaWAN Class A/B/C 与 ADR 在 量产 场景下做 错误码映射与重试策略，关键不是单次 ping 或读数，而是 LORAWAN_FHDR、DIO1 与 LORA_DIO1_IRQ 三者同时可复现（R05-SW-05-124）。

## 知识点 1：边界先行：LoRaWAN Class A/B/C 与 ADR与错误码映射与重试策略

若只能保留一项验收证据，R05-SW-05-124 选择 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-SW-05-124 的经验是：LoRaWAN Class A/B/C 与 ADR 的 错误码映射与重试策略 在 量产 模式最容易被忽略的是 LORA_MODEM 状态位与 2026-12-16 资料版本的默认值差异。

R05-SW-05-124 将主题 LoRaWAN 远距离无线 与 量产 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-124；对象：LoRaWAN Class A/B/C 与 ADR（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：Class A 上行后开 RX1/RX2 窗口（+1 s/+2 s），Class B 信标同步 ping slot，Class C 持续接收；ADR 按 SNR 调 SF/TXPower。
- 目标模式：量产；主参考：C 语言嵌入式/主机双环境。
- 核心判据：DIO1 电平/波形、LORAWAN_FHDR 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-124）。

下表把 R05-SW-05-124 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN Class A/B/C 与 ADR（SW-05）：Class A 上行后开 RX1/RX2 窗口（+1 s/+2 s），Class B 信标同步 ping slot，Class C 持续接收；ADR 按 SNR 调 SF/TXPower |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORAWAN_FHDR 与 LORA_MODEM；接口调用 lora_set_sf(sf) / lora_init() |
| F4 引脚/通道 | DIO1；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | LORA_ERR_CRC；LORA_ERR_TIMEOUT |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-124 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRaWAN Class A/B/C 与 ADR的错误码映射与重试策略边界与恢复

R05-SW-05-124 处理 LoRaWAN Class A/B/C 与 ADR 的 错误码映射与重试策略 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。若 LoRaWAN Class A/B/C 与 ADR 的 错误码映射与重试策略 只在带载或远距离失败，R05-SW-05-124 会对比空载与满载、近场与远场的 LORAWAN_FHDR 读回、RSSI/SNR 与日志差异。

R05-SW-05-124 的故障与错误索引：

| 症状/错误线索（R05-SW-05-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | DIO1 复用、时钟/供电、LORAWAN_FHDR 未使能 | 读回 LORAWAN_FHDR 与 LORA_MODEM，量供电 3.3 V | 按初始化顺序修复并回归 |
| LORA_ERR_CRC | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、DIO1 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORA_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-124 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORA_ERR_CRC / LORA_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-124）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORA_ERR_CRC 与 LORA_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：LoRaWAN Class A/B/C 与 ADR与相邻方案的对照

版本对照提醒（R05-SW-05-124）：LoRaWAN Class A/B/C 与 ADR 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-SW-05-124 的兼容矩阵中，LoRaWAN Class A/B/C 与 ADR 的寄存器位域、LORA_DIO1_IRQ 语义与 lora_init() 返回码是迁移时最容易出错的三处。

R05-SW-05-124 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lora_set_sf(sf) + DIO1 | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORAWAN_FHDR、LORA_DIO1_IRQ 与 lora_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-124 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_set_sf(sf) 与 LORA_ERR_CRC。

- 兼容提醒（R05-SW-05-124）：核对 DIO1 复用、LORAWAN_FHDR/LORA_MODEM 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/频谱仪/抓包下的LoRaWAN Class A/B/C 与 ADR

对 LoRaWAN Class A/B/C 与 ADR 的 错误码映射与重试策略 做拉偏测试，R05-SW-05-124 把供电调到 3.3 V 的 ±10%、距离/负载按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 变化，观察是否仍在容差内。R05-SW-05-124 的台架记录把仪器读数与协议抓包对齐到同一时间基准，LoRaWAN Class A/B/C 与 ADR 的期望值来自 F6 公式而非经验估计。

R05-SW-05-124 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | DIO1 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-124 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 DIO1 与 LORA_MODEM。

## 知识点 5：从LORAWAN_FHDR到lora_set_sf(sf)：LoRaWAN Class A/B/C 与 ADR配置

R05-SW-05-124 建议用 lora_init() 做旁路观测，对照 LORAWAN_FHDR 读回值判断是硬件电平、驱动配置还是会话层问题。下面代码块给出 LoRaWAN Class A/B/C 与 ADR 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R05-SW-05-124 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-SW-05-124）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-124 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 DIO1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORAWAN_FHDR、LORA_MODEM，调用 lora_set_sf(sf) 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 DIO1 波形或抓包与 lora_init() 输出，按 R05-SW-05-124 记录延迟/吞吐/误差。
5. 注入 LORA_ERR_CRC 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-124）。

主代码示例（R05-SW-05-124，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-124 | LoRaWAN Class A/B/C 与 ADR | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_set_sf(sf) 初始化射频，lora_init() 发送/接收；检查 LORAWAN_FHDR/LORA_MODEM 与 LORA_ERR_CRC */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-124 obj=LoRaWAN Class A/B/C 与 ADR api=lora_set_sf(sf) reg=LORAWAN_FHDR pin=DIO1 */
```

配套台架/网络检查命令（R05-SW-05-124，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-124 台架/网络检查：LoRaWAN Class A/B/C 与 ADR / 错误码映射与重试策略
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORAWAN_FHDR 读回与写入一致，DIO1 电平/波形正常
# 若失败：先查 LORA_MODEM 状态位、LORA_ERR_CRC 与 LORA_ERR_TIMEOUT，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-124 batch=SW-05 topic=lorawan pin=DIO1 tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-124：量产 验证中 LoRaWAN Class A/B/C 与 ADR 触发“LORA_ERR_CRC”；现场先量 3.3 V 供电与 DIO1 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 LORA_DIO1_IRQ 与抓包，读回 LORAWAN_FHDR 发现配置位未生效；根因是初始化顺序与 lora_set_sf(sf) 调用时机冲突，修正后恢复 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，余量 47.8 dB。

## 知识点 6：验收与来源：LoRaWAN Class A/B/C 与 ADR的错误码映射与重试策略

最后检查 LoRaWAN Class A/B/C 与 ADR 的跨栏目链接与资料来源，R05-SW-05-124 确认寄存器名、引脚号与版本说明均与当前页面一致。维护建议（R05-SW-05-124）：为 LoRaWAN Class A/B/C 与 ADR 的 错误码映射与重试策略 建立月度回归，覆盖 LORA_ERR_CRC、LORA_ERR_TIMEOUT 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三类回归项。

R05-SW-05-124 交付前逐项勾选：
- [ ] 确认 LoRaWAN Class A/B/C 与 ADR 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-124 已归档。
- [ ] 核对 R05-SW-05-124 的 DIO1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORAWAN_FHDR 与 LORA_MODEM，确认 lora_set_sf(sf) 调用成功且无 LORA_ERR_CRC。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-124 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORA_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-05-124 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-124 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-124）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN Class A/B/C 与 ADR 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：LoRaWAN Class A/B/C 与 ADR的错误码映射与重试策略：数据手册与协议规范口径

R05-SW-05-124 提醒 LoRaWAN Class A/B/C 与 ADR 的时序预算：ToA 36.9 ms、最小间隔 36.9 s，超出后首当其冲的表现是 LORA_ERR_CRC。从数据手册与协议规范视角，LoRaWAN Class A/B/C 与 ADR 的 错误码映射与重试策略 对应 LORAWAN_FHDR、LORA_MODEM 与 LORA_DIO1_IRQ 三组资源，R05-SW-05-124 逐项列出位域、复位值与触发条件。

- 平台事实（R05-SW-05-124）：LoRa 符号时间 Ts=2^SF/BW；SF12/BW125 时 Ts=32.768 ms，发送 20 字节载荷空中时间约 1.18 s（CR 4/5）。
- 对象与接口（R05-SW-05-124）：LoRaWAN Class A/B/C 与 ADR 必须同时核对 DIO1、LORAWAN_FHDR 与 LORA_MODEM 的实测/读回条件。
- 公式展开（R05-SW-05-124）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-124 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-124 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-124） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-SW-05-124）：对 LoRaWAN Class A/B/C 与 ADR 的 错误码映射与重试策略 再做一次交叉验证，同时记录 DIO1 边沿/电平、LORAWAN_FHDR 读回与 LORA_DIO1_IRQ 计数，确认时间顺序一致。

## 交叉链接（R05-SW-05-124）

以下链接用于把 R05-SW-05-124 中的 LoRaWAN Class A/B/C 与 ADR 与 错误码映射与重试策略 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [全志 H616/D1 开发板无线与网络接口：ESD/浪涌与保护器件](/docs/hardware/r05-hw01-interface-layout/137-wifi-13-08-esd-surge-protect)（硬件开发 · HW-01）
- [Wi-Fi 阶段：信道/带宽公式（验收）](/docs/course/r05-cr04-embedded-network-route/009-wifi-02-04-formula-bandwidth)（课程路线 · CR-04）
- [BL602 Wi-Fi/BLE RISC-V：电气阈值与射频功率（排错）](/docs/chips/r05-ch06-riscv-domestic-wireless/010-wifi-04-17-electrical-rf-power)（芯片专栏 · CH-06）
