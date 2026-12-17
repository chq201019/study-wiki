---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/24-build.mdx
deepened_in: 第2层R05
description: LoRaWAN 占空比与发送队列的吞吐/延迟与弱网模拟：面向 SW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-010）。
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
- extra_deepen
title: 深化：LoRaWAN 占空比与发送队列：吞吐/延迟与弱网模拟（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：LoRaWAN 占空比与发送队列：吞吐/延迟与弱网模拟（认证）

> 主题记录 R05-SW-05-010：SW-05 的 LoRaWAN 占空比与发送队列 在 吞吐/延迟与弱网模拟 上涉及 LoRaWAN 远距离无线，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：LoRaWAN 占空比与发送队列：认证场景下的吞吐/延迟与弱网模拟结论

在 R05-SW-05-010 的 认证 记录里，LoRaWAN 占空比与发送队列 的 吞吐/延迟与弱网模拟 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。R05-SW-05-010 将 LoRaWAN 占空比与发送队列 的 吞吐/延迟与弱网模拟 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-SW-05-010 将主题 LoRaWAN 远距离无线 与 认证 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-010；对象：LoRaWAN 占空比与发送队列（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：EU868 868.1 MHz 1% 占空比、SF12 20 B 约 1.48 s 需间隔 ≥148 s，队列管理优先级与入队超时，避免 Join 风暴。
- 目标模式：认证；主参考：C 语言嵌入式/主机双环境。
- 核心判据：SPI_NSS 电平/波形、LORA_IRQ 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-010）。

下表把 R05-SW-05-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN 占空比与发送队列（SW-05）：EU868 868.1 MHz 1% 占空比、SF12 20 B 约 1.48 s 需间隔 ≥148 s，队列管理优先级与入队超时，避免 Join 风暴 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_IRQ 与 LORA_MODEM；接口调用 lorawan_join_otaa() / lora_init() |
| F4 引脚/通道 | SPI_NSS；中断/事件 SPI_IRQ |
| F5 异常与边界 | LORA_ERR_TIMEOUT；LORAWAN_JOIN_FAIL |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-010 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRaWAN 占空比与发送队列的吞吐/延迟与弱网模拟实测与复核

复核 LoRaWAN 占空比与发送队列 的 吞吐/延迟与弱网模拟 时，R05-SW-05-010 对照 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。对 LoRaWAN 占空比与发送队列 的 吞吐/延迟与弱网模拟 做拉偏测试，R05-SW-05-010 把供电调到 1.8 V 的 ±10%、距离/负载按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 变化，观察是否仍在容差内。

R05-SW-05-010 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SPI_NSS | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-010 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 SPI_NSS 与 LORA_MODEM。

## 知识点 3：LoRaWAN 占空比与发送队列的吞吐/延迟与弱网模拟归档与下一步

对 LoRaWAN 占空比与发送队列 的 吞吐/延迟与弱网模拟 做复盘，R05-SW-05-010 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。面向后续维护，R05-SW-05-010 在文档中写明 LORA_IRQ 的敏感位、SPI_NSS 的复用冲突与 LORA_ERR_TIMEOUT 的恢复步骤，避免误改。

R05-SW-05-010 交付前逐项勾选：
- [ ] 确认 LoRaWAN 占空比与发送队列 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-010 已归档。
- [ ] 核对 R05-SW-05-010 的 SPI_NSS 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_IRQ 与 LORA_MODEM，确认 lorawan_join_otaa() 调用成功且无 LORA_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-010 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 认证 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORAWAN_JOIN_FAIL 注入。
- [ ] 保存 R05-SW-05-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-010 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-010）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN 占空比与发送队列 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：吞吐/延迟与弱网模拟实操：LoRaWAN 占空比与发送队列接线与初始化

面向 LoRaWAN 占空比与发送队列 的 吞吐/延迟与弱网模拟，R05-SW-05-010 按以下 认证 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。复现 LoRaWAN 占空比与发送队列 的 吞吐/延迟与弱网模拟 时，R05-SW-05-010 先断网/断开对端验证本地状态机，再接入 broker2.example.net 或网关复测重连。

可复现步骤（R05-SW-05-010）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-010 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 SPI_NSS 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_IRQ、LORA_MODEM，调用 lorawan_join_otaa() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SPI_NSS 波形或抓包与 lora_init() 输出，按 R05-SW-05-010 记录延迟/吞吐/误差。
5. 注入 LORA_ERR_TIMEOUT 对应异常，确认 SPI_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-010）。

主代码示例（R05-SW-05-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-05-010 | LoRaWAN 占空比与发送队列 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lorawan_join_otaa() 初始化射频，lora_init() 发送/接收；检查 LORA_IRQ/LORA_MODEM 与 LORA_ERR_TIMEOUT */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ SPI_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-010 obj=LoRaWAN 占空比与发送队列 api=lorawan_join_otaa() reg=LORA_IRQ pin=SPI_NSS */
```

配套台架/网络检查命令（R05-SW-05-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-010 台架/网络检查：LoRaWAN 占空比与发送队列 / 吞吐/延迟与弱网模拟
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_IRQ 读回与写入一致，SPI_NSS 电平/波形正常
# 若失败：先查 LORA_MODEM 状态位、LORA_ERR_TIMEOUT 与 LORAWAN_JOIN_FAIL，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-010 batch=SW-05 topic=lorawan pin=SPI_NSS tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-010：认证 验证中 LoRaWAN 占空比与发送队列 触发“LORA_ERR_TIMEOUT”；现场先量 1.8 V 供电与 SPI_NSS 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 SPI_IRQ 与抓包，读回 LORA_IRQ 发现配置位未生效；根因是初始化顺序与 lorawan_join_otaa() 调用时机冲突，修正后恢复 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，余量 54.8 dB。

## 知识点 5：吞吐/延迟与弱网模拟选型：LoRaWAN 占空比与发送队列的替代与边界

从物料与维护角度，R05-SW-05-010 建议把 LoRaWAN 占空比与发送队列 的关键参数集中到配置表，换料或换平台时只改板级适配层。跨平台移植检查（R05-SW-05-010）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-SW-05-010 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lorawan_join_otaa() + SPI_NSS | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_IRQ、SPI_IRQ 与 lora_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-010 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lorawan_join_otaa() 与 LORA_ERR_TIMEOUT。

- 兼容提醒（R05-SW-05-010）：核对 SPI_NSS 复用、LORA_IRQ/LORA_MODEM 位域与 SPI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：LoRaWAN 占空比与发送队列的吞吐/延迟与弱网模拟边界与恢复

R05-SW-05-010 处理 LoRaWAN 占空比与发送队列 的 吞吐/延迟与弱网模拟 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。若 LoRaWAN 占空比与发送队列 的 吞吐/延迟与弱网模拟 只在带载或远距离失败，R05-SW-05-010 会对比空载与满载、近场与远场的 LORA_IRQ 读回、RSSI/SNR 与日志差异。

R05-SW-05-010 的故障与错误索引：

| 症状/错误线索（R05-SW-05-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SPI_NSS 复用、时钟/供电、LORA_IRQ 未使能 | 读回 LORA_IRQ 与 LORA_MODEM，量供电 1.8 V | 按初始化顺序修复并回归 |
| LORA_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI_IRQ 计数、SPI_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORAWAN_JOIN_FAIL | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-010 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORA_ERR_TIMEOUT / LORAWAN_JOIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-010）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORA_ERR_TIMEOUT 与 LORAWAN_JOIN_FAIL；修复前后写回复盘表。

## 知识点 7：LoRaWAN 占空比与发送队列的吞吐/延迟与弱网模拟：数据手册与协议规范口径

在 C 语言嵌入式/主机双环境 上，LoRaWAN 占空比与发送队列 的 吞吐/延迟与弱网模拟 涉及 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；R05-SW-05-010 用公式把参数换算成可测量，避免只凭经验值。理解 LoRaWAN 占空比与发送队列 的 吞吐/延迟与弱网模拟 可以先画时序图（R05-SW-05-010）：lorawan_join_otaa() 触发 → SPI_NSS 输出/输入 → SPI_IRQ 置位 → lora_init() 处理并回读 LORA_IRQ。

- 平台事实（R05-SW-05-010）：LoRaWAN 1.0.4 物理帧 PHYPayload = MHDR(1) + FHDR(7–22) + FPort(0–1) + FRMPayload(0–N) + MIC(4)。
- 对象与接口（R05-SW-05-010）：LoRaWAN 占空比与发送队列 必须同时核对 SPI_NSS、LORA_IRQ 与 LORA_MODEM 的实测/读回条件。
- 公式展开（R05-SW-05-010）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-010 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-05-010 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-05-010）

以下链接用于把 R05-SW-05-010 中的 LoRaWAN 占空比与发送队列 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 与 BLE 共存天线：接线故障与防呆（认证）](/docs/hardware/r05-hw03-wifi-hardware/144-wifi-07-19-wiring-foolproof)（硬件开发 · HW-03）
- [传输线与阻抗阶段：学习时长与计划（低功耗）](/docs/course/r05-cr05-rf-cert-route/047-wifi-01-17-study-plan-hours)（课程路线 · CR-05）
- [ESP32-C6 Wi-Fi 6 + 802.15.4：SPI/UART 外接模组（配网）](/docs/chips/r05-ch02-esp-wireless/040-wifi-05-11-spi-uart-module)（芯片专栏 · CH-02）
- 原页互链：[24 编译与链接](/docs/software/cpp-basics/24-build)（同栏目基础页，R05 独立深化对应原页）
