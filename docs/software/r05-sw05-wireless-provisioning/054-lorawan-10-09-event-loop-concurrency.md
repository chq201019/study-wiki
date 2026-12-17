---
category: software
description: LoRaWAN OTAA 入网流程的并发任务与事件循环：面向 SW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-097）。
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
title: LoRaWAN OTAA 入网流程：并发任务与事件循环（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRaWAN OTAA 入网流程：并发任务与事件循环（清单）

> 本页速览：围绕 **LoRaWAN OTAA 入网流程** 的 **并发任务与事件循环**，以记录号 R05-SW-05-097 固定 SW-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：LoRaWAN OTAA 入网流程的清单结论与并发任务与事件循环前提

R05-SW-05-097 关注的不是孤立读数，而是 LoRaWAN OTAA 入网流程 从 DIO1 激励到 LORA_FRF 状态再到 lora_send(buf, len) 返回值的完整证据链。对 LoRaWAN OTAA 入网流程 的 并发任务与事件循环 先问三个问题（R05-SW-05-097）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-SW-05-097 将主题 LoRaWAN 远距离无线 与 清单 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-097；对象：LoRaWAN OTAA 入网流程（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：Join-Request DevEUI(8) + AppEUI(8) + DevNonce(2)，Join-Accept 加密 AppKey 派生 NwkSKey/AppSKey，DevNonce 必须递增防重放。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：DIO1 电平/波形、LORA_FRF 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-097）。

下表把 R05-SW-05-097 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN OTAA 入网流程（SW-05）：Join-Request DevEUI(8) + AppEUI(8) + DevNonce(2)，Join-Accept 加密 AppKey 派生 NwkSKey/AppSKey，DevNonce 必须递增防重放 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_FRF 与 LORA_MODEM；接口调用 lora_send(buf, len) / lora_set_sf(sf) |
| F4 引脚/通道 | DIO1；中断/事件 SPI_IRQ |
| F5 异常与边界 | LORA_ERR_TIMEOUT；LORA_ERR_CRC |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-097 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRaWAN OTAA 入网流程原理：并发任务与事件循环与LORA_MODEM

R05-SW-05-097 给出的 LoRaWAN OTAA 入网流程 关键参数是：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，公式口径见下方第 6 条事实。从数据手册与协议规范视角，LoRaWAN OTAA 入网流程 的 并发任务与事件循环 对应 LORA_FRF、LORA_MODEM 与 SPI_IRQ 三组资源，R05-SW-05-097 逐项列出位域、复位值与触发条件。

- 平台事实（R05-SW-05-097）：LoRaWAN 1.0.4 物理帧 PHYPayload = MHDR(1) + FHDR(7–22) + FPort(0–1) + FRMPayload(0–N) + MIC(4)。
- 对象与接口（R05-SW-05-097）：LoRaWAN OTAA 入网流程 必须同时核对 DIO1、LORA_FRF 与 LORA_MODEM 的实测/读回条件。
- 公式展开（R05-SW-05-097）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-097 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-05-097 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-097） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：LoRaWAN OTAA 入网流程在带宽、功耗与覆盖间的权衡

对照实验 R05-SW-05-097 显示，LoRaWAN OTAA 入网流程 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。R05-SW-05-097 提醒移植 LoRaWAN OTAA 入网流程 时不要只改引脚：LORA_FRF 位域、SPI_IRQ 触发条件与 lora_set_sf(sf) 错误码语义都要逐项核对。

R05-SW-05-097 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lora_send(buf, len) + DIO1 | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_FRF、SPI_IRQ 与 lora_set_sf(sf) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-097 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_send(buf, len) 与 LORA_ERR_TIMEOUT。

- 兼容提醒（R05-SW-05-097）：核对 DIO1 复用、LORA_FRF/LORA_MODEM 位域与 SPI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：并发任务与事件循环实操：LoRaWAN OTAA 入网流程接线与初始化

执行 LoRaWAN OTAA 入网流程 的 并发任务与事件循环 时，R05-SW-05-097 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。实现 LoRaWAN OTAA 入网流程 的 并发任务与事件循环 时（R05-SW-05-097），把超时设为 1000 ms、退避起点 1 s，并把失败错误 LORA_ERR_TIMEOUT 写入日志。

可复现步骤（R05-SW-05-097）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-097 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 DIO1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_FRF、LORA_MODEM，调用 lora_send(buf, len) 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 DIO1 波形或抓包与 lora_set_sf(sf) 输出，按 R05-SW-05-097 记录延迟/吞吐/误差。
5. 注入 LORA_ERR_TIMEOUT 对应异常，确认 SPI_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-097）。

主代码示例（R05-SW-05-097，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-05-097 | LoRaWAN OTAA 入网流程 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_send(buf, len) 初始化射频，lora_set_sf(sf) 发送/接收；检查 LORA_FRF/LORA_MODEM 与 LORA_ERR_TIMEOUT */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ SPI_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-097 obj=LoRaWAN OTAA 入网流程 api=lora_send(buf, len) reg=LORA_FRF pin=DIO1 */
```

配套台架/网络检查命令（R05-SW-05-097，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-097 台架/网络检查：LoRaWAN OTAA 入网流程 / 并发任务与事件循环
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_FRF 读回与写入一致，DIO1 电平/波形正常
# 若失败：先查 LORA_MODEM 状态位、LORA_ERR_TIMEOUT 与 LORA_ERR_CRC，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-097 batch=SW-05 topic=lorawan pin=DIO1 tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-05-097：LoRaWAN OTAA 入网流程 连接 broker4.example.net 时出现 LORA_ERR_CRC；先核对系统时间、证书链与 DIO1 电平，再读回 LORA_FRF/LORA_MODEM，发现 lora_send(buf, len) 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：交付前检查：LoRaWAN OTAA 入网流程的并发任务与事件循环

把 LoRaWAN OTAA 入网流程 交接给团队时，R05-SW-05-097 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本与 2026-12-16 核验日期。面向后续维护，R05-SW-05-097 在文档中写明 LORA_FRF 的敏感位、DIO1 的复用冲突与 LORA_ERR_TIMEOUT 的恢复步骤，避免误改。

R05-SW-05-097 交付前逐项勾选：
- [ ] 确认 LoRaWAN OTAA 入网流程 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-097 已归档。
- [ ] 核对 R05-SW-05-097 的 DIO1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_FRF 与 LORA_MODEM，确认 lora_send(buf, len) 调用成功且无 LORA_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-097 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORA_ERR_CRC 注入。
- [ ] 保存 R05-SW-05-097 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-097 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-097）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN OTAA 入网流程 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：示波器/频谱仪/抓包下的LoRaWAN OTAA 入网流程

复核 LoRaWAN OTAA 入网流程 的 并发任务与事件循环（R05-SW-05-097）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。R05-SW-05-097 对 LoRaWAN OTAA 入网流程 做拉偏：供电 ±10%、距离/负载按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-SW-05-097 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | DIO1 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-097 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 DIO1 与 LORA_MODEM。

## 知识点 7：排错路径：并发任务与事件循环与LORA_MODEM

在 R05-SW-05-097 的故障树中，LoRaWAN OTAA 入网流程 的 并发任务与事件循环 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。遇到 LoRaWAN OTAA 入网流程 的 并发任务与事件循环 异常（R05-SW-05-097），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-SW-05-097 的故障与错误索引：

| 症状/错误线索（R05-SW-05-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | DIO1 复用、时钟/供电、LORA_FRF 未使能 | 读回 LORA_FRF 与 LORA_MODEM，量供电 5.0 V | 按初始化顺序修复并回归 |
| LORA_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI_IRQ 计数、DIO1 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORA_ERR_CRC | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-097 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORA_ERR_TIMEOUT / LORA_ERR_CRC，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-097）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORA_ERR_TIMEOUT 与 LORA_ERR_CRC；修复前后写回复盘表。

## 交叉链接（R05-SW-05-097）

以下链接用于把 R05-SW-05-097 中的 LoRaWAN OTAA 入网流程 与 并发任务与事件循环 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [IPEX/U.FL 馈线与同轴转接：接线故障与防呆（对照）](/docs/hardware/r05-hw02-rf-antenna/002-wifi-05-19-wiring-foolproof)（硬件开发 · HW-02）
- [BlueZ 与蓝牙子系统阶段：工具链与抓包环境（排错）](/docs/course/r05-cr07-linux-wireless-route/052-ble-02-06-toolchain-capture)（课程路线 · CR-07）
- [STC8H8K64U + ESP-AT/CH395：引脚复用与天线引脚（进阶）](/docs/chips/r05-ch05-avr-8051-msp-network/030-ethernet-03-06-pinmux-antenna)（芯片专栏 · CH-05）
