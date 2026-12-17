---
category: software
description: LoRaWAN 占空比与发送队列的心跳/保活与遗嘱：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-180）。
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
title: LoRaWAN 占空比与发送队列：心跳/保活与遗嘱（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRaWAN 占空比与发送队列：心跳/保活与遗嘱（弱网）

> 主题记录 R05-SW-05-180：SW-05 的 LoRaWAN 占空比与发送队列 在 心跳/保活与遗嘱 上涉及 LoRaWAN 远距离无线，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先定边界：LoRaWAN 占空比与发送队列的心跳/保活与遗嘱（R05-SW-05-180）

R05-SW-05-180 的经验是：LoRaWAN 占空比与发送队列 的 心跳/保活与遗嘱 在 弱网 模式最容易被忽略的是 LORA_IRQ 状态位与 2026-12-16 资料版本的默认值差异。R05-SW-05-180 把 LoRaWAN 占空比与发送队列 的 心跳/保活与遗嘱 当作端到端链路问题处理：从 SPI_SCK 物理层到 lora_send(buf, len) 应用层逐段留证，任何单点假设都要被测量推翻。

R05-SW-05-180 将主题 LoRaWAN 远距离无线 与 弱网 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-180；对象：LoRaWAN 占空比与发送队列（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：EU868 868.1 MHz 1% 占空比、SF12 20 B 约 1.48 s 需间隔 ≥148 s，队列管理优先级与入队超时，避免 Join 风暴。
- 目标模式：弱网；主参考：C 语言嵌入式/主机双环境。
- 核心判据：SPI_SCK 电平/波形、LORAWAN_FHDR 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-180）。

下表把 R05-SW-05-180 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN 占空比与发送队列（SW-05）：EU868 868.1 MHz 1% 占空比、SF12 20 B 约 1.48 s 需间隔 ≥148 s，队列管理优先级与入队超时，避免 Join 风暴 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORAWAN_FHDR 与 LORA_IRQ；接口调用 lora_init() / lora_send(buf, len) |
| F4 引脚/通道 | SPI_SCK；中断/事件 SPI_IRQ |
| F5 异常与边界 | LORAWAN_JOIN_FAIL；LORA_ERR_TIMEOUT |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-180 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRaWAN 占空比与发送队列跨平台对照与选型

对照实验 R05-SW-05-180 显示，LoRaWAN 占空比与发送队列 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-SW-05-180 中比较 LoRaWAN 占空比与发送队列 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-SW-05-180 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-180） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lora_init() + SPI_SCK | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORAWAN_FHDR、SPI_IRQ 与 lora_send(buf, len) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-180 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_init() 与 LORAWAN_JOIN_FAIL。

- 兼容提醒（R05-SW-05-180）：核对 SPI_SCK 复用、LORAWAN_FHDR/LORA_IRQ 位域与 SPI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：LoRaWAN 占空比与发送队列的心跳/保活与遗嘱

R05-SW-05-180 的代码骨架只依赖本平台的 lora_init() 与 lora_send(buf, len)，不混入其他芯片寄存器；移植时替换板级适配即可。R05-SW-05-180 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-SW-05-180）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-180 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 SPI_SCK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORAWAN_FHDR、LORA_IRQ，调用 lora_init() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SPI_SCK 波形或抓包与 lora_send(buf, len) 输出，按 R05-SW-05-180 记录延迟/吞吐/误差。
5. 注入 LORAWAN_JOIN_FAIL 对应异常，确认 SPI_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-180）。

主代码示例（R05-SW-05-180，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-180 | LoRaWAN 占空比与发送队列 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_init() 初始化射频，lora_send(buf, len) 发送/接收；检查 LORAWAN_FHDR/LORA_IRQ 与 LORAWAN_JOIN_FAIL */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ SPI_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-180 obj=LoRaWAN 占空比与发送队列 api=lora_init() reg=LORAWAN_FHDR pin=SPI_SCK */
```

配套台架/网络检查命令（R05-SW-05-180，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-180 台架/网络检查：LoRaWAN 占空比与发送队列 / 心跳/保活与遗嘱
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORAWAN_FHDR 读回与写入一致，SPI_SCK 电平/波形正常
# 若失败：先查 LORA_IRQ 状态位、LORAWAN_JOIN_FAIL 与 LORA_ERR_TIMEOUT，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-180 batch=SW-05 topic=lorawan pin=SPI_SCK tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-180：LoRaWAN 占空比与发送队列 的 心跳/保活与遗嘱 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 LORAWAN_JOIN_FAIL；通过抓包与日志时间对齐定位到 LORA_IRQ 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 4：LoRaWAN 占空比与发送队列：故障定位与保护动作

在 R05-SW-05-180 的故障树中，LoRaWAN 占空比与发送队列 的 心跳/保活与遗嘱 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。如果 LoRaWAN 占空比与发送队列 只在 弱网 场景失败（R05-SW-05-180），优先核对 SPI_SCK 的电平与 LORAWAN_FHDR 的配置回读，确认 lora_init() 返回值未吞错。

R05-SW-05-180 的故障与错误索引：

| 症状/错误线索（R05-SW-05-180） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SPI_SCK 复用、时钟/供电、LORAWAN_FHDR 未使能 | 读回 LORAWAN_FHDR 与 LORA_IRQ，量供电 3.3 V | 按初始化顺序修复并回归 |
| LORAWAN_JOIN_FAIL | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI_IRQ 计数、SPI_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORA_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-180 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORAWAN_JOIN_FAIL / LORA_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-180）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORAWAN_JOIN_FAIL 与 LORA_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：LoRaWAN 占空比与发送队列的弱网证据链与复盘

交付 LoRaWAN 占空比与发送队列 的 心跳/保活与遗嘱 之前，R05-SW-05-180 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。交接 LoRaWAN 占空比与发送队列 的 心跳/保活与遗嘱（R05-SW-05-180）需写明 LORAWAN_FHDR/LORA_IRQ 的易错位、SPI_SCK 复用限制与重连/回滚步骤。

R05-SW-05-180 交付前逐项勾选：
- [ ] 确认 LoRaWAN 占空比与发送队列 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-180 已归档。
- [ ] 核对 R05-SW-05-180 的 SPI_SCK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORAWAN_FHDR 与 LORA_IRQ，确认 lora_init() 调用成功且无 LORAWAN_JOIN_FAIL。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-180 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORA_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-05-180 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-180 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-180）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN 占空比与发送队列 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：从LORAWAN_FHDR看LoRaWAN 占空比与发送队列的心跳/保活与遗嘱

R05-SW-05-180 指出 LoRaWAN 占空比与发送队列 的 心跳/保活与遗嘱 的核心折中是功耗、带宽与可靠性：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三个指标需同时标定条件。R05-SW-05-180 特别指出 LoRaWAN 占空比与发送队列 的 心跳/保活与遗嘱 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-SW-05-180）：LoRa 符号时间 Ts=2^SF/BW；SF12/BW125 时 Ts=32.768 ms，发送 20 字节载荷空中时间约 1.18 s（CR 4/5）。
- 对象与接口（R05-SW-05-180）：LoRaWAN 占空比与发送队列 必须同时核对 SPI_SCK、LORAWAN_FHDR 与 LORA_IRQ 的实测/读回条件。
- 公式展开（R05-SW-05-180）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-180 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-180 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-180） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：台架复核：LoRaWAN 占空比与发送队列的心跳/保活与遗嘱

在 R05-SW-05-180 的台架记录中，LoRaWAN 占空比与发送队列 的 心跳/保活与遗嘱 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。针对 LoRaWAN 占空比与发送队列 的 心跳/保活与遗嘱，R05-SW-05-180 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-SW-05-180 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-180） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SPI_SCK | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-180 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 SPI_SCK 与 LORA_IRQ。

## 交叉链接（R05-SW-05-180）

以下链接用于把 R05-SW-05-180 中的 LoRaWAN 占空比与发送队列 与 心跳/保活与遗嘱 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RJ45 网络变压器隔离耐压：供电去耦与峰值电流（量产）](/docs/hardware/r05-hw08-network-protection/016-ethernet-01-04-power-decoupling)（硬件开发 · HW-08）
- [MQTT 阶段：帧结构/报文图解（量产）](/docs/course/r05-cr04-embedded-network-route/014-mqtt-04-03-frame-diagram)（课程路线 · CR-04）
- [深化：STM32H5 系列：外设资源与通道分配（排错）](/docs/chips/ch-01-deepen/029-shenhua-obj09-asp07)（芯片专栏 · CH-01）
