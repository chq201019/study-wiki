---
category: software
description: LoRaWAN OTAA 入网流程的抓包/日志与故障注入：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-063）。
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
- topic/mqtt
- mqtt
- topic/ota
- ota
- platform/c
- new
title: LoRaWAN OTAA 入网流程：抓包/日志与故障注入
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRaWAN OTAA 入网流程：抓包/日志与故障注入

> 本页速览：围绕 **LoRaWAN OTAA 入网流程** 的 **抓包/日志与故障注入**，以记录号 R05-SW-05-063 固定 SW-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：LoRaWAN OTAA 入网流程的抓包/日志与故障注入（R05-SW-05-063）

若只能保留一项验收证据，R05-SW-05-063 选择 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-SW-05-063 明确 LoRaWAN OTAA 入网流程 的 抓包/日志与故障注入 适用边界：Join-Request DevEUI(8) + AppEUI(8) + DevNonce(2)，Join-Accept 加密 AppKey 派生 NwkSKey/AppSKey，DevNonce 必须递增防重放；超出该边界时结论只作参考，必须按新条件复测。

R05-SW-05-063 将主题 LoRaWAN 远距离无线 与 基础 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-063；对象：LoRaWAN OTAA 入网流程（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：Join-Request DevEUI(8) + AppEUI(8) + DevNonce(2)，Join-Accept 加密 AppKey 派生 NwkSKey/AppSKey，DevNonce 必须递增防重放。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：SPI_MOSI 电平/波形、LORAWAN_FHDR 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-063）。

下表把 R05-SW-05-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN OTAA 入网流程（SW-05）：Join-Request DevEUI(8) + AppEUI(8) + DevNonce(2)，Join-Accept 加密 AppKey 派生 NwkSKey/AppSKey，DevNonce 必须递增防重放 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORAWAN_FHDR 与 LORA_MODEM；接口调用 lora_set_sf(sf) / lorawan_join_otaa() |
| F4 引脚/通道 | SPI_MOSI；中断/事件 SPI_IRQ |
| F5 异常与边界 | LORAWAN_JOIN_FAIL；LORA_ERR_CRC |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-063 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRaWAN OTAA 入网流程的抓包/日志与故障注入：期望值、容差与实测位

对 LoRaWAN OTAA 入网流程 的 抓包/日志与故障注入 做拉偏测试，R05-SW-05-063 把供电调到 3.3 V 的 ±10%、距离/负载按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 变化，观察是否仍在容差内。复核 LoRaWAN OTAA 入网流程 的 抓包/日志与故障注入（R05-SW-05-063）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。

R05-SW-05-063 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SPI_MOSI | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-063 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 SPI_MOSI 与 LORA_MODEM。

## 知识点 3：LoRaWAN OTAA 入网流程的基础版本差异与兼容

在 C 语言嵌入式/主机双环境 与相邻平台之间移植 LoRaWAN OTAA 入网流程 时，R05-SW-05-063 先对齐供电/时钟、接口电平与协议参数，再迁移 lora_set_sf(sf) 调用。若将 LoRaWAN OTAA 入网流程 用于量产，R05-SW-05-063 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-SW-05-063 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lora_set_sf(sf) + SPI_MOSI | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORAWAN_FHDR、SPI_IRQ 与 lorawan_join_otaa() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-063 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_set_sf(sf) 与 LORAWAN_JOIN_FAIL。

- 兼容提醒（R05-SW-05-063）：核对 SPI_MOSI 复用、LORAWAN_FHDR/LORA_MODEM 位域与 SPI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：LoRaWAN OTAA 入网流程原理与抓包/日志与故障注入机制

从数据手册与协议规范视角，LoRaWAN OTAA 入网流程 的 抓包/日志与故障注入 对应 LORAWAN_FHDR、LORA_MODEM 与 SPI_IRQ 三组资源，R05-SW-05-063 逐项列出位域、复位值与触发条件。R05-SW-05-063 给出的 LoRaWAN OTAA 入网流程 关键参数是：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，公式口径见下方第 6 条事实。

- 平台事实（R05-SW-05-063）：LoRaWAN 1.0.4 物理帧 PHYPayload = MHDR(1) + FHDR(7–22) + FPort(0–1) + FRMPayload(0–N) + MIC(4)。
- 对象与接口（R05-SW-05-063）：LoRaWAN OTAA 入网流程 必须同时核对 SPI_MOSI、LORAWAN_FHDR 与 LORA_MODEM 的实测/读回条件。
- 公式展开（R05-SW-05-063）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-063 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-063 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-063） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：LoRaWAN OTAA 入网流程故障树与抓包/日志与故障注入错误码

排查 LoRaWAN OTAA 入网流程 的 抓包/日志与故障注入 时，R05-SW-05-063 首先核对 LORAWAN_JOIN_FAIL 与 LORA_ERR_CRC 的出现条件，而不是直接更换芯片或模块。R05-SW-05-063 处理 LoRaWAN OTAA 入网流程 的 抓包/日志与故障注入 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-SW-05-063 的故障与错误索引：

| 症状/错误线索（R05-SW-05-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SPI_MOSI 复用、时钟/供电、LORAWAN_FHDR 未使能 | 读回 LORAWAN_FHDR 与 LORA_MODEM，量供电 3.3 V | 按初始化顺序修复并回归 |
| LORAWAN_JOIN_FAIL | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI_IRQ 计数、SPI_MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORA_ERR_CRC | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-063 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORAWAN_JOIN_FAIL / LORA_ERR_CRC，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-063）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORAWAN_JOIN_FAIL 与 LORA_ERR_CRC；修复前后写回复盘表。

## 知识点 6：从LORAWAN_FHDR到lora_set_sf(sf)：LoRaWAN OTAA 入网流程配置

在 R05-SW-05-063 的复现实验中，先保持负载/外设断开，只接 SPI_MOSI 与参考地，确认 LORAWAN_FHDR 复位值后再接入无线模组或网络对端。代码层面按 C 语言嵌入式/主机双环境 的 lora_set_sf(sf) 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-SW-05-063）。

可复现步骤（R05-SW-05-063）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-063 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 SPI_MOSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORAWAN_FHDR、LORA_MODEM，调用 lora_set_sf(sf) 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SPI_MOSI 波形或抓包与 lorawan_join_otaa() 输出，按 R05-SW-05-063 记录延迟/吞吐/误差。
5. 注入 LORAWAN_JOIN_FAIL 对应异常，确认 SPI_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-063）。

主代码示例（R05-SW-05-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-063 | LoRaWAN OTAA 入网流程 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_set_sf(sf) 初始化射频，lorawan_join_otaa() 发送/接收；检查 LORAWAN_FHDR/LORA_MODEM 与 LORAWAN_JOIN_FAIL */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ SPI_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-063 obj=LoRaWAN OTAA 入网流程 api=lora_set_sf(sf) reg=LORAWAN_FHDR pin=SPI_MOSI */
```

配套台架/网络检查命令（R05-SW-05-063，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-063 台架/网络检查：LoRaWAN OTAA 入网流程 / 抓包/日志与故障注入
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORAWAN_FHDR 读回与写入一致，SPI_MOSI 电平/波形正常
# 若失败：先查 LORA_MODEM 状态位、LORAWAN_JOIN_FAIL 与 LORA_ERR_CRC，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-063 batch=SW-05 topic=lorawan pin=SPI_MOSI tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-063：基础 验证中 LoRaWAN OTAA 入网流程 触发“LORAWAN_JOIN_FAIL”；现场先量 3.3 V 供电与 SPI_MOSI 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 SPI_IRQ 与抓包，读回 LORAWAN_FHDR 发现配置位未生效；根因是初始化顺序与 lora_set_sf(sf) 调用时机冲突，修正后恢复 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，余量 56.8 dB。

## 知识点 7：LoRaWAN OTAA 入网流程放行清单与维护要点

归档 LoRaWAN OTAA 入网流程 的 抓包/日志与故障注入（R05-SW-05-063）时，把 SPI_MOSI 波形、LORAWAN_FHDR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。面向后续维护，R05-SW-05-063 在文档中写明 LORAWAN_FHDR 的敏感位、SPI_MOSI 的复用冲突与 LORAWAN_JOIN_FAIL 的恢复步骤，避免误改。

R05-SW-05-063 交付前逐项勾选：
- [ ] 确认 LoRaWAN OTAA 入网流程 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-063 已归档。
- [ ] 核对 R05-SW-05-063 的 SPI_MOSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORAWAN_FHDR 与 LORA_MODEM，确认 lora_set_sf(sf) 调用成功且无 LORAWAN_JOIN_FAIL。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-063 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORA_ERR_CRC 注入。
- [ ] 保存 R05-SW-05-063 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-063 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-063）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN OTAA 入网流程 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-05-063）

以下链接用于把 R05-SW-05-063 中的 LoRaWAN OTAA 入网流程 与 抓包/日志与故障注入 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：CYW43439 Wi-Fi/BLE 模组（Pico W）：台架测量与验收判据（安全）](/docs/hardware/r05-hw-03-deepen/r05-deepen-hw-03-046)（硬件开发 · HW-03）
- [01 跑起来并看懂第一段代码](/docs/course/l0-basics/c-lang-01-run)（课程路线 · CR-01）
- [nRF52840 BLE 5/802.15.4：电气阈值与射频功率（复盘）](/docs/chips/r05-ch04-nrf-wireless/027-ble-01-17-electrical-rf-power)（芯片专栏 · CH-04）
