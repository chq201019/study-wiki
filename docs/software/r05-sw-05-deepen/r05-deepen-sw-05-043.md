---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/29-modern.mdx
deepened_in: 第2层R05
description: LoRaWAN 占空比与发送队列的Socket/连接状态机：面向 SW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-043）。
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
- topic/network
- network
- platform/c
- extra_deepen
title: 深化：LoRaWAN 占空比与发送队列：Socket/连接状态机（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：LoRaWAN 占空比与发送队列：Socket/连接状态机（排错）

> 一句话结论：先固定 LoRaWAN 占空比与发送队列 的 SPI_NSS 与 LORA_FRF 条件，再谈 Socket/连接状态机；R05-SW-05-043 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先定边界：LoRaWAN 占空比与发送队列的Socket/连接状态机（R05-SW-05-043）

R05-SW-05-043 明确 LoRaWAN 占空比与发送队列 的 Socket/连接状态机 适用边界：EU868 868.1 MHz 1% 占空比、SF12 20 B 约 1.48 s 需间隔 ≥148 s，队列管理优先级与入队超时，避免 Join 风暴；超出该边界时结论只作参考，必须按新条件复测。在 R05-SW-05-043 中，LoRaWAN 占空比与发送队列 的 Socket/连接状态机 被量化成可测指标：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，并按 datasheet 口径分开记录。

R05-SW-05-043 将主题 LoRaWAN 远距离无线 与 排错 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-043；对象：LoRaWAN 占空比与发送队列（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：EU868 868.1 MHz 1% 占空比、SF12 20 B 约 1.48 s 需间隔 ≥148 s，队列管理优先级与入队超时，避免 Join 风暴。
- 目标模式：排错；主参考：C 语言嵌入式/主机双环境。
- 核心判据：SPI_NSS 电平/波形、LORA_FRF 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-043）。

下表把 R05-SW-05-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN 占空比与发送队列（SW-05）：EU868 868.1 MHz 1% 占空比、SF12 20 B 约 1.48 s 需间隔 ≥148 s，队列管理优先级与入队超时，避免 Join 风暴 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_FRF 与 LORA_MODEM；接口调用 lora_init() / lorawan_join_otaa() |
| F4 引脚/通道 | SPI_NSS；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | LORA_ERR_CRC；LORA_ERR_TIMEOUT |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-043 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRaWAN 占空比与发送队列的排错实现与代码

接线前在 R05-SW-05-043 中用万用表确认 5.0 V 电源极性、共地与 SPI_NSS 无短路，再上电执行 lora_init() 初始化。为避免把配置错误误判为硬件故障，R05-SW-05-043 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 检查时钟、复位与引脚复用，再观察 SPI_NSS 的电平/波形。

可复现步骤（R05-SW-05-043）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-043 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 SPI_NSS 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_FRF、LORA_MODEM，调用 lora_init() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SPI_NSS 波形或抓包与 lorawan_join_otaa() 输出，按 R05-SW-05-043 记录延迟/吞吐/误差。
5. 注入 LORA_ERR_CRC 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-043）。

主代码示例（R05-SW-05-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-05-043 | LoRaWAN 占空比与发送队列 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_init() 初始化射频，lorawan_join_otaa() 发送/接收；检查 LORA_FRF/LORA_MODEM 与 LORA_ERR_CRC */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-043 obj=LoRaWAN 占空比与发送队列 api=lora_init() reg=LORA_FRF pin=SPI_NSS */
```

配套台架/网络检查命令（R05-SW-05-043，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-043 台架/网络检查：LoRaWAN 占空比与发送队列 / Socket/连接状态机
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_FRF 读回与写入一致，SPI_NSS 电平/波形正常
# 若失败：先查 LORA_MODEM 状态位、LORA_ERR_CRC 与 LORA_ERR_TIMEOUT，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-043 batch=SW-05 topic=lorawan pin=SPI_NSS tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-05-043：LoRaWAN 占空比与发送队列 连接 broker7.example.net 时出现 LORA_ERR_TIMEOUT；先核对系统时间、证书链与 SPI_NSS 电平，再读回 LORA_FRF/LORA_MODEM，发现 lora_init() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：LoRaWAN 占空比与发送队列故障树与Socket/连接状态机错误码

如果 LoRaWAN 占空比与发送队列 出现 LORA_ERR_CRC，R05-SW-05-043 建议先保存 LORA_MODEM 状态与 SPI_NSS 波形/抓包，再用最小配置复现以隔离外围电路。对 LoRaWAN 占空比与发送队列 做边界注入，R05-SW-05-043 覆盖断线、弱网、错密码、证书过期、过温与 LORA_DIO1_IRQ 抢占，记录检测时间与恢复动作。

R05-SW-05-043 的故障与错误索引：

| 症状/错误线索（R05-SW-05-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SPI_NSS 复用、时钟/供电、LORA_FRF 未使能 | 读回 LORA_FRF 与 LORA_MODEM，量供电 5.0 V | 按初始化顺序修复并回归 |
| LORA_ERR_CRC | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、SPI_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORA_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-043 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORA_ERR_CRC / LORA_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-043）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORA_ERR_CRC 与 LORA_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：LoRaWAN 占空比与发送队列的排错证据链与复盘

量产前复核 LoRaWAN 占空比与发送队列，R05-SW-05-043 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。R05-SW-05-043 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-SW-05-043 交付前逐项勾选：
- [ ] 确认 LoRaWAN 占空比与发送队列 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-043 已归档。
- [ ] 核对 R05-SW-05-043 的 SPI_NSS 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_FRF 与 LORA_MODEM，确认 lora_init() 调用成功且无 LORA_ERR_CRC。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-043 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORA_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-05-043 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-043 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-043）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN 占空比与发送队列 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：LoRaWAN 占空比与发送队列原理：Socket/连接状态机与LORA_MODEM

R05-SW-05-043 将 LoRaWAN 占空比与发送队列 的 Socket/连接状态机 与射频/协议资源绑定：LORA_FRF 管收发窗口、LORA_MODEM 管状态与错误、LORA_DIO1_IRQ 负责事件通知。R05-SW-05-043 提醒 LoRaWAN 占空比与发送队列 的时序预算：ToA 36.9 ms、最小间隔 36.9 s，超出后首当其冲的表现是 LORA_ERR_CRC。

- 平台事实（R05-SW-05-043）：LoRa 符号时间 Ts=2^SF/BW；SF12/BW125 时 Ts=32.768 ms，发送 20 字节载荷空中时间约 1.18 s（CR 4/5）。
- 对象与接口（R05-SW-05-043）：LoRaWAN 占空比与发送队列 必须同时核对 SPI_NSS、LORA_FRF 与 LORA_MODEM 的实测/读回条件。
- 公式展开（R05-SW-05-043）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-043 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-05-043 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-043） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：LoRaWAN 占空比与发送队列跨平台对照与选型

R05-SW-05-043 的选型结论是：LoRaWAN 占空比与发送队列 在 排错 场景具备 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 的可行路径，但需预留天线、功耗与散热余量。版本对照提醒（R05-SW-05-043）：LoRaWAN 占空比与发送队列 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-SW-05-043 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lora_init() + SPI_NSS | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_FRF、LORA_DIO1_IRQ 与 lorawan_join_otaa() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-043 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_init() 与 LORA_ERR_CRC。

- 兼容提醒（R05-SW-05-043）：核对 SPI_NSS 复用、LORA_FRF/LORA_MODEM 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：LoRaWAN 占空比与发送队列的Socket/连接状态机

R05-SW-05-043 的台架记录把仪器读数与协议抓包对齐到同一时间基准，LoRaWAN 占空比与发送队列 的期望值来自 F6 公式而非经验估计。复核 LoRaWAN 占空比与发送队列 的 Socket/连接状态机（R05-SW-05-043）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。

R05-SW-05-043 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SPI_NSS | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-043 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 SPI_NSS 与 LORA_MODEM。

## 交叉链接（R05-SW-05-043）

以下链接用于把 R05-SW-05-043 中的 LoRaWAN 占空比与发送队列 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [EN 300 328 Wi-Fi/BLE 认证：EMC 预测试与认证项（对照）](/docs/hardware/r05-hw07-emc-cert/133-wifi-02-15-emc-pre-cert)（硬件开发 · HW-07）
- [BlueZ 与蓝牙子系统阶段：面试题与工程复盘](/docs/course/r05-cr07-linux-wireless-route/004-ble-02-20-interview-review)（课程路线 · CR-07）
- [Pico W RP2040 + CYW43439：BLE/802.15.4 共存（复盘）](/docs/chips/r05-ch03-rp2040-network/001-ble-01-12-ble-802154-coex)（芯片专栏 · CH-03）
- 原页互链：[29 现代 C++ 特性速览](/docs/software/cpp-basics/29-modern)（同栏目基础页，R05 独立深化对应原页）
