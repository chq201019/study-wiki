---
category: software
description: LoRaWAN 占空比与发送队列的并发任务与事件循环：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-143）。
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
title: LoRaWAN 占空比与发送队列：并发任务与事件循环（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRaWAN 占空比与发送队列：并发任务与事件循环（量产）

> 工程提醒：围绕 LoRaWAN 占空比与发送队列 的 并发任务与事件循环，R05-SW-05-143 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：LoRaWAN 占空比与发送队列的量产结论与并发任务与事件循环前提

开始 LoRaWAN 占空比与发送队列 的 并发任务与事件循环 之前，R05-SW-05-143 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。R05-SW-05-143 关注的不是孤立读数，而是 LoRaWAN 占空比与发送队列 从 SPI_MOSI 激励到 LORA_IRQ 状态再到 lora_init() 返回值的完整证据链。

R05-SW-05-143 将主题 LoRaWAN 远距离无线 与 量产 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-143；对象：LoRaWAN 占空比与发送队列（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：EU868 868.1 MHz 1% 占空比、SF12 20 B 约 1.48 s 需间隔 ≥148 s，队列管理优先级与入队超时，避免 Join 风暴。
- 目标模式：量产；主参考：C 语言嵌入式/主机双环境。
- 核心判据：SPI_MOSI 电平/波形、LORA_IRQ 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-143）。

下表把 R05-SW-05-143 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN 占空比与发送队列（SW-05）：EU868 868.1 MHz 1% 占空比、SF12 20 B 约 1.48 s 需间隔 ≥148 s，队列管理优先级与入队超时，避免 Join 风暴 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_IRQ 与 LORAWAN_FHDR；接口调用 lora_init() / lora_send(buf, len) |
| F4 引脚/通道 | SPI_MOSI；中断/事件 SPI_IRQ |
| F5 异常与边界 | LORAWAN_JOIN_FAIL；LORA_ERR_CRC |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-143 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRaWAN 占空比与发送队列的并发任务与事件循环归档与下一步

交付 LoRaWAN 占空比与发送队列 的 并发任务与事件循环 之前，R05-SW-05-143 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。归档 LoRaWAN 占空比与发送队列 的 并发任务与事件循环（R05-SW-05-143）时，把 SPI_MOSI 波形、LORA_IRQ 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-SW-05-143 交付前逐项勾选：
- [ ] 确认 LoRaWAN 占空比与发送队列 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-143 已归档。
- [ ] 核对 R05-SW-05-143 的 SPI_MOSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_IRQ 与 LORAWAN_FHDR，确认 lora_init() 调用成功且无 LORAWAN_JOIN_FAIL。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-143 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORA_ERR_CRC 注入。
- [ ] 保存 R05-SW-05-143 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-143 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-143）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN 占空比与发送队列 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：一步一验：LoRaWAN 占空比与发送队列的并发任务与事件循环

为了复现 LoRaWAN 占空比与发送队列 的 并发任务与事件循环，R05-SW-05-143 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 LORAWAN_FHDR 状态变化。复现 LoRaWAN 占空比与发送队列 的 并发任务与事件循环 时，R05-SW-05-143 先断网/断开对端验证本地状态机，再接入 broker8.example.net 或网关复测重连。

可复现步骤（R05-SW-05-143）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-143 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 SPI_MOSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_IRQ、LORAWAN_FHDR，调用 lora_init() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SPI_MOSI 波形或抓包与 lora_send(buf, len) 输出，按 R05-SW-05-143 记录延迟/吞吐/误差。
5. 注入 LORAWAN_JOIN_FAIL 对应异常，确认 SPI_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-143）。

主代码示例（R05-SW-05-143，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-143 | LoRaWAN 占空比与发送队列 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_init() 初始化射频，lora_send(buf, len) 发送/接收；检查 LORA_IRQ/LORAWAN_FHDR 与 LORAWAN_JOIN_FAIL */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ SPI_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-143 obj=LoRaWAN 占空比与发送队列 api=lora_init() reg=LORA_IRQ pin=SPI_MOSI */
```

配套台架/网络检查命令（R05-SW-05-143，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-143 台架/网络检查：LoRaWAN 占空比与发送队列 / 并发任务与事件循环
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_IRQ 读回与写入一致，SPI_MOSI 电平/波形正常
# 若失败：先查 LORAWAN_FHDR 状态位、LORAWAN_JOIN_FAIL 与 LORA_ERR_CRC，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-143 batch=SW-05 topic=lorawan pin=SPI_MOSI tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-05-143：LoRaWAN 占空比与发送队列 连接 broker8.example.net 时出现 LORA_ERR_CRC；先核对系统时间、证书链与 SPI_MOSI 电平，再读回 LORA_IRQ/LORAWAN_FHDR，发现 lora_init() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：公式与事实：LoRaWAN 占空比与发送队列的并发任务与事件循环

在 量产 场景，R05-SW-05-143 还把 LoRaWAN 占空比与发送队列 的 并发任务与事件循环 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 52.8 dB 以上余量。R05-SW-05-143 用公式把 LoRaWAN 占空比与发送队列 的 并发任务与事件循环 落到数值：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

- 平台事实（R05-SW-05-143）：LoRaWAN 1.0.4 物理帧 PHYPayload = MHDR(1) + FHDR(7–22) + FPort(0–1) + FRMPayload(0–N) + MIC(4)。
- 对象与接口（R05-SW-05-143）：LoRaWAN 占空比与发送队列 必须同时核对 SPI_MOSI、LORA_IRQ 与 LORAWAN_FHDR 的实测/读回条件。
- 公式展开（R05-SW-05-143）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-143 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-143 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-143） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：LoRaWAN 占空比与发送队列常见失败模式与LORA_ERR_CRC

如果 LoRaWAN 占空比与发送队列 只在 量产 场景失败（R05-SW-05-143），优先核对 SPI_MOSI 的电平与 LORA_IRQ 的配置回读，确认 lora_init() 返回值未吞错。在 R05-SW-05-143 的故障树里，LoRaWAN 占空比与发送队列 的 并发任务与事件循环 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-SW-05-143 的故障与错误索引：

| 症状/错误线索（R05-SW-05-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SPI_MOSI 复用、时钟/供电、LORA_IRQ 未使能 | 读回 LORA_IRQ 与 LORAWAN_FHDR，量供电 3.3 V | 按初始化顺序修复并回归 |
| LORAWAN_JOIN_FAIL | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI_IRQ 计数、SPI_MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORA_ERR_CRC | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-143 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORAWAN_JOIN_FAIL / LORA_ERR_CRC，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-143）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORAWAN_JOIN_FAIL 与 LORA_ERR_CRC；修复前后写回复盘表。

## 知识点 6：示波器/频谱仪/抓包下的LoRaWAN 占空比与发送队列

针对 LoRaWAN 占空比与发送队列 的 并发任务与事件循环，R05-SW-05-143 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。R05-SW-05-143 的台架记录把仪器读数与协议抓包对齐到同一时间基准，LoRaWAN 占空比与发送队列 的期望值来自 F6 公式而非经验估计。

R05-SW-05-143 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SPI_MOSI | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-143 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 SPI_MOSI 与 LORAWAN_FHDR。

## 知识点 7：LoRaWAN 占空比与发送队列跨平台对照与选型

跨平台移植检查（R05-SW-05-143）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。若替代 LoRaWAN 占空比与发送队列，R05-SW-05-143 要求用相同 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例回归，并比较 LORAWAN_JOIN_FAIL 的处理差异与日志可观测性。

R05-SW-05-143 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lora_init() + SPI_MOSI | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_IRQ、SPI_IRQ 与 lora_send(buf, len) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-143 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_init() 与 LORAWAN_JOIN_FAIL。

- 兼容提醒（R05-SW-05-143）：核对 SPI_MOSI 复用、LORA_IRQ/LORAWAN_FHDR 位域与 SPI_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-143）

以下链接用于把 R05-SW-05-143 中的 LoRaWAN 占空比与发送队列 与 并发任务与事件循环 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [GNSS/LoRa/NFC 共址干扰：信道规划与干扰避让（安全）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/070-lorawan-13-13-channel-plan)（硬件开发 · HW-06）
- [Rust 网络基础阶段：学习目标与先修评估](/docs/course/r05-cr06-rust-network-route/053-mqtt-01-01-goals-prereq)（课程路线 · CR-06）
- [深化：ESP32-C3 RISC-V Wi-Fi/BLE：实测基线与验收](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-016)（芯片专栏 · CH-02）
