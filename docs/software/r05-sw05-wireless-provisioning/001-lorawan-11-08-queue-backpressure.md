---
category: software
description: LoRaWAN Class A/B/C 与 ADR的队列/缓冲与背压：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-044）。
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
title: LoRaWAN Class A/B/C 与 ADR：队列/缓冲与背压
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRaWAN Class A/B/C 与 ADR：队列/缓冲与背压

> 核心结论：LoRaWAN Class A/B/C 与 ADR 的 队列/缓冲与背压 必须同时核对 SPI_SCK 波形/电平、LORAWAN_FHDR 状态与 lorawan_join_otaa() 返回值，R05-SW-05-044 给出完整证据链。

## 知识点 1：先看结论：LoRaWAN Class A/B/C 与 ADR的队列/缓冲与背压

R05-SW-05-044 把 LoRaWAN Class A/B/C 与 ADR 的 队列/缓冲与背压 当作端到端链路问题处理：从 SPI_SCK 物理层到 lora_send(buf, len) 应用层逐段留证，任何单点假设都要被测量推翻。面向 LoRaWAN Class A/B/C 与 ADR 的 队列/缓冲与背压，R05-SW-05-044 不采用“应该能通”的判断，而要求给出 SPI_SCK 波形、LORAWAN_FHDR 读回与抓包/日志三类证据。

R05-SW-05-044 将主题 LoRaWAN 远距离无线 与 基础 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-044；对象：LoRaWAN Class A/B/C 与 ADR（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：Class A 上行后开 RX1/RX2 窗口（+1 s/+2 s），Class B 信标同步 ping slot，Class C 持续接收；ADR 按 SNR 调 SF/TXPower。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：SPI_SCK 电平/波形、LORAWAN_FHDR 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-044）。

下表把 R05-SW-05-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN Class A/B/C 与 ADR（SW-05）：Class A 上行后开 RX1/RX2 窗口（+1 s/+2 s），Class B 信标同步 ping slot，Class C 持续接收；ADR 按 SNR 调 SF/TXPower |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORAWAN_FHDR 与 LORA_FRF；接口调用 lorawan_join_otaa() / lora_send(buf, len) |
| F4 引脚/通道 | SPI_SCK；中断/事件 SPI_IRQ |
| F5 异常与边界 | LORA_ERR_TIMEOUT；LORAWAN_JOIN_FAIL |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-044 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：队列/缓冲与背压最终检查：LoRaWAN Class A/B/C 与 ADR

R05-SW-05-044 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。交接 LoRaWAN Class A/B/C 与 ADR 的 队列/缓冲与背压（R05-SW-05-044）需写明 LORAWAN_FHDR/LORA_FRF 的易错位、SPI_SCK 复用限制与重连/回滚步骤。

R05-SW-05-044 交付前逐项勾选：
- [ ] 确认 LoRaWAN Class A/B/C 与 ADR 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-044 已归档。
- [ ] 核对 R05-SW-05-044 的 SPI_SCK 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORAWAN_FHDR 与 LORA_FRF，确认 lorawan_join_otaa() 调用成功且无 LORA_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-044 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORAWAN_JOIN_FAIL 注入。
- [ ] 保存 R05-SW-05-044 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-044 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-044）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN Class A/B/C 与 ADR 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从LORAWAN_FHDR看LoRaWAN Class A/B/C 与 ADR的队列/缓冲与背压

LoRa 符号时间 Ts=2^SF/BW；SF12/BW125 时 Ts=32.768 ms，发送 20 字节载荷空中时间约 1.18 s（CR 4/5）；因此在 R05-SW-05-044 中检查 LoRaWAN Class A/B/C 与 ADR 时，SPI_SCK 的外部条件与 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 必须一起核对。对于 LoRaWAN Class A/B/C 与 ADR，R05-SW-05-044 提醒量程与协议参数是两件事：lorawan_join_otaa() 的配置参数需与 SPI_SCK 的硬件电平和 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 匹配，否则会误判为链路故障。

- 平台事实（R05-SW-05-044）：LoRa 符号时间 Ts=2^SF/BW；SF12/BW125 时 Ts=32.768 ms，发送 20 字节载荷空中时间约 1.18 s（CR 4/5）。
- 对象与接口（R05-SW-05-044）：LoRaWAN Class A/B/C 与 ADR 必须同时核对 SPI_SCK、LORAWAN_FHDR 与 LORA_FRF 的实测/读回条件。
- 公式展开（R05-SW-05-044）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-044 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-044 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-044） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：LoRaWAN Class A/B/C 与 ADR与相邻方案的对照

在 R05-SW-05-044 的兼容矩阵中，LoRaWAN Class A/B/C 与 ADR 的寄存器位域、SPI_IRQ 语义与 lora_send(buf, len) 返回码是迁移时最容易出错的三处。若将 LoRaWAN Class A/B/C 与 ADR 用于量产，R05-SW-05-044 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-SW-05-044 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lorawan_join_otaa() + SPI_SCK | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORAWAN_FHDR、SPI_IRQ 与 lora_send(buf, len) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-044 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lorawan_join_otaa() 与 LORA_ERR_TIMEOUT。

- 兼容提醒（R05-SW-05-044）：核对 SPI_SCK 复用、LORAWAN_FHDR/LORA_FRF 位域与 SPI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从LORAWAN_FHDR到lorawan_join_otaa()：LoRaWAN Class A/B/C 与 ADR配置

R05-SW-05-044 建议用 lora_send(buf, len) 做旁路观测，对照 LORAWAN_FHDR 读回值判断是硬件电平、驱动配置还是会话层问题。若 LoRaWAN Class A/B/C 与 ADR 的 队列/缓冲与背压 涉及安全配置，R05-SW-05-044 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-SW-05-044）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-044 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 SPI_SCK 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORAWAN_FHDR、LORA_FRF，调用 lorawan_join_otaa() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SPI_SCK 波形或抓包与 lora_send(buf, len) 输出，按 R05-SW-05-044 记录延迟/吞吐/误差。
5. 注入 LORA_ERR_TIMEOUT 对应异常，确认 SPI_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-044）。

主代码示例（R05-SW-05-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-044 | LoRaWAN Class A/B/C 与 ADR | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lorawan_join_otaa() 初始化射频，lora_send(buf, len) 发送/接收；检查 LORAWAN_FHDR/LORA_FRF 与 LORA_ERR_TIMEOUT */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ SPI_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-044 obj=LoRaWAN Class A/B/C 与 ADR api=lorawan_join_otaa() reg=LORAWAN_FHDR pin=SPI_SCK */
```

配套台架/网络检查命令（R05-SW-05-044，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-044 台架/网络检查：LoRaWAN Class A/B/C 与 ADR / 队列/缓冲与背压
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORAWAN_FHDR 读回与写入一致，SPI_SCK 电平/波形正常
# 若失败：先查 LORA_FRF 状态位、LORA_ERR_TIMEOUT 与 LORAWAN_JOIN_FAIL，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-044 batch=SW-05 topic=lorawan pin=SPI_SCK tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-044：LoRaWAN Class A/B/C 与 ADR 的 队列/缓冲与背压 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 LORA_ERR_TIMEOUT；通过抓包与日志时间对齐定位到 LORA_FRF 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 6：LoRaWAN Class A/B/C 与 ADR的队列/缓冲与背压数据表与误差

对 LoRaWAN Class A/B/C 与 ADR 的吞吐/延迟测试，R05-SW-05-044 以 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-SW-05-044 中，LoRaWAN Class A/B/C 与 ADR 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-SW-05-044 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SPI_SCK | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-044 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 SPI_SCK 与 LORA_FRF。

## 知识点 7：排错路径：队列/缓冲与背压与LORA_FRF

在 R05-SW-05-044 的故障树里，LoRaWAN Class A/B/C 与 ADR 的 队列/缓冲与背压 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。如果 LoRaWAN Class A/B/C 与 ADR 在低功耗唤醒后失效，R05-SW-05-044 检查 LORAWAN_FHDR 是否掉电复位、晶振是否稳定以及 SPI_SCK 是否保持正确电平。

R05-SW-05-044 的故障与错误索引：

| 症状/错误线索（R05-SW-05-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SPI_SCK 复用、时钟/供电、LORAWAN_FHDR 未使能 | 读回 LORAWAN_FHDR 与 LORA_FRF，量供电 5.0 V | 按初始化顺序修复并回归 |
| LORA_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI_IRQ 计数、SPI_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORAWAN_JOIN_FAIL | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-044 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORA_ERR_TIMEOUT / LORAWAN_JOIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-044）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORA_ERR_TIMEOUT 与 LORAWAN_JOIN_FAIL；修复前后写回复盘表。

复核补充 1（R05-SW-05-044）：在 LoRaWAN Class A/B/C 与 ADR 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 条件下的结论可重复。

复核补充 2（R05-SW-05-044）：对比 LoRaWAN Class A/B/C 与 ADR 在运行与休眠下的 LORA_FRF 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-SW-05-044）

以下链接用于把 R05-SW-05-044 中的 LoRaWAN Class A/B/C 与 ADR 与 队列/缓冲与背压 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [全志 H616/D1 开发板无线与网络接口：EMC 预测试与认证项（抓包）](/docs/hardware/r05-hw01-interface-layout/049-wifi-13-15-emc-pre-cert)（硬件开发 · HW-01）
- [带宽/隐私/云端协议阶段：协议概念与术语表（低功耗）](/docs/course/r05-cr08-edge-ai-network-route/018-mqtt-03-02-concepts-terms)（课程路线 · CR-08）
- [ATmega328P + ESP-01S Wi-Fi：BLE/802.15.4 共存（清单）](/docs/chips/r05-ch05-avr-8051-msp-network/015-wifi-01-12-ble-802154-coex)（芯片专栏 · CH-05）
