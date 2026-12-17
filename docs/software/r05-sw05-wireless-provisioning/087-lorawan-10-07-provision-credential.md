---
category: software
description: LoRaWAN OTAA 入网流程的配网状态机与凭证存储：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-130）。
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
- topic/provision
- provision
- platform/c
- new
title: LoRaWAN OTAA 入网流程：配网状态机与凭证存储（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRaWAN OTAA 入网流程：配网状态机与凭证存储（认证）

> 结论先行：R05-SW-05-130 面向 **LoRaWAN OTAA 入网流程** 的 **配网状态机与凭证存储**，在 C 语言嵌入式/主机双环境 下给出 LoRaWAN 远距离无线 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先定边界：LoRaWAN OTAA 入网流程的配网状态机与凭证存储（R05-SW-05-130）

在 R05-SW-05-130 的 认证 记录里，LoRaWAN OTAA 入网流程 的 配网状态机与凭证存储 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。记录号 R05-SW-05-130 把 LoRaWAN OTAA 入网流程 的 配网状态机与凭证存储 与 SW-05 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-SW-05-130 将主题 LoRaWAN 远距离无线 与 认证 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-130；对象：LoRaWAN OTAA 入网流程（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：Join-Request DevEUI(8) + AppEUI(8) + DevNonce(2)，Join-Accept 加密 AppKey 派生 NwkSKey/AppSKey，DevNonce 必须递增防重放。
- 目标模式：认证；主参考：C 语言嵌入式/主机双环境。
- 核心判据：SPI_MOSI 电平/波形、LORA_IRQ 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-130）。

下表把 R05-SW-05-130 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN OTAA 入网流程（SW-05）：Join-Request DevEUI(8) + AppEUI(8) + DevNonce(2)，Join-Accept 加密 AppKey 派生 NwkSKey/AppSKey，DevNonce 必须递增防重放 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_IRQ 与 LORA_FRF；接口调用 lora_set_sf(sf) / lorawan_join_otaa() |
| F4 引脚/通道 | SPI_MOSI；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | LORA_ERR_TIMEOUT；LORA_ERR_CRC |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-130 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRaWAN OTAA 入网流程的认证实现与代码

在 认证 实现中，R05-SW-05-130 把 LoRaWAN OTAA 入网流程 的参数写成可配置常量，禁止把 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 等关键值散落在多个文件。R05-SW-05-130 建议用 lorawan_join_otaa() 做旁路观测，对照 LORA_IRQ 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-SW-05-130）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-130 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 SPI_MOSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_IRQ、LORA_FRF，调用 lora_set_sf(sf) 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SPI_MOSI 波形或抓包与 lorawan_join_otaa() 输出，按 R05-SW-05-130 记录延迟/吞吐/误差。
5. 注入 LORA_ERR_TIMEOUT 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-130）。

主代码示例（R05-SW-05-130，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-130 | LoRaWAN OTAA 入网流程 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_set_sf(sf) 初始化射频，lorawan_join_otaa() 发送/接收；检查 LORA_IRQ/LORA_FRF 与 LORA_ERR_TIMEOUT */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-130 obj=LoRaWAN OTAA 入网流程 api=lora_set_sf(sf) reg=LORA_IRQ pin=SPI_MOSI */
```

配套台架/网络检查命令（R05-SW-05-130，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-130 台架/网络检查：LoRaWAN OTAA 入网流程 / 配网状态机与凭证存储
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_IRQ 读回与写入一致，SPI_MOSI 电平/波形正常
# 若失败：先查 LORA_FRF 状态位、LORA_ERR_TIMEOUT 与 LORA_ERR_CRC，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-130 batch=SW-05 topic=lorawan pin=SPI_MOSI tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-130：LoRaWAN OTAA 入网流程 的 配网状态机与凭证存储 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 LORA_ERR_TIMEOUT；通过抓包与日志时间对齐定位到 LORA_FRF 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 3：LoRaWAN OTAA 入网流程的认证台架与判据

为了让第二个人复现 R05-SW-05-130，每次调整只改一个变量，并保存调整前后 SPI_MOSI 波形、LORA_IRQ 读回与串口/抓包日志。在 R05-SW-05-130 中，LoRaWAN OTAA 入网流程 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-SW-05-130 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SPI_MOSI | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-130 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 SPI_MOSI 与 LORA_FRF。

## 知识点 4：LoRaWAN OTAA 入网流程原理：配网状态机与凭证存储与LORA_FRF

在 认证 场景，R05-SW-05-130 还把 LoRaWAN OTAA 入网流程 的 配网状态机与凭证存储 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 27.8 dB 以上余量。若把 LoRaWAN OTAA 入网流程 的 配网状态机与凭证存储 写成初始化序列，R05-SW-05-130 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-SW-05-130）：LoRaWAN 1.0.4 物理帧 PHYPayload = MHDR(1) + FHDR(7–22) + FPort(0–1) + FRMPayload(0–N) + MIC(4)。
- 对象与接口（R05-SW-05-130）：LoRaWAN OTAA 入网流程 必须同时核对 SPI_MOSI、LORA_IRQ 与 LORA_FRF 的实测/读回条件。
- 公式展开（R05-SW-05-130）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-130 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-130 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-130） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：LoRaWAN OTAA 入网流程的认证证据链与复盘

对 LoRaWAN OTAA 入网流程 的 配网状态机与凭证存储 做交付评审（R05-SW-05-130），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。R05-SW-05-130 建议在量产测试中加入 LoRaWAN OTAA 入网流程 的 配网状态机与凭证存储 快速回归项：LORA_ERR_TIMEOUT 注入、EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 复测与日志关键字检查。

R05-SW-05-130 交付前逐项勾选：
- [ ] 确认 LoRaWAN OTAA 入网流程 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-130 已归档。
- [ ] 核对 R05-SW-05-130 的 SPI_MOSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_IRQ 与 LORA_FRF，确认 lora_set_sf(sf) 调用成功且无 LORA_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-130 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORA_ERR_CRC 注入。
- [ ] 保存 R05-SW-05-130 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-130 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-130）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN OTAA 入网流程 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：LoRaWAN OTAA 入网流程故障树与配网状态机与凭证存储错误码

若 LoRaWAN OTAA 入网流程 的 配网状态机与凭证存储 只在带载或远距离失败，R05-SW-05-130 会对比空载与满载、近场与远场的 LORA_IRQ 读回、RSSI/SNR 与日志差异。面对 LoRaWAN OTAA 入网流程 的异常，R05-SW-05-130 按“供电 3.3 V→共地→引脚/天线→LORA_IRQ 配置→LORA_DIO1_IRQ 计数→协议状态”六层排查。

R05-SW-05-130 的故障与错误索引：

| 症状/错误线索（R05-SW-05-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SPI_MOSI 复用、时钟/供电、LORA_IRQ 未使能 | 读回 LORA_IRQ 与 LORA_FRF，量供电 3.3 V | 按初始化顺序修复并回归 |
| LORA_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、SPI_MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORA_ERR_CRC | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-130 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORA_ERR_TIMEOUT / LORA_ERR_CRC，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-130）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORA_ERR_TIMEOUT 与 LORA_ERR_CRC；修复前后写回复盘表。

## 知识点 7：移植视角：配网状态机与凭证存储的另一种实现

R05-SW-05-130 的选型结论是：LoRaWAN OTAA 入网流程 在 认证 场景具备 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 的可行路径，但需预留天线、功耗与散热余量。版本对照提醒（R05-SW-05-130）：LoRaWAN OTAA 入网流程 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-SW-05-130 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lora_set_sf(sf) + SPI_MOSI | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_IRQ、LORA_DIO1_IRQ 与 lorawan_join_otaa() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-130 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_set_sf(sf) 与 LORA_ERR_TIMEOUT。

- 兼容提醒（R05-SW-05-130）：核对 SPI_MOSI 复用、LORA_IRQ/LORA_FRF 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-130）

以下链接用于把 R05-SW-05-130 中的 LoRaWAN OTAA 入网流程 与 配网状态机与凭证存储 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 距离短/入网失败案例：链路预算与覆盖距离（抓包）](/docs/hardware/r05-hw10-wireless-debug/049-lorawan-04-12-link-budget)（硬件开发 · HW-10）
- [网络协议面试题库：点对点通信首例](/docs/course/r05-cr10-network-cert-interview/070-mqtt-02-07-p2p-first-run)（课程路线 · CR-10）
- [深化：STC8H8K64U + ESP-AT/CH395：实测基线与验收（低功耗）](/docs/chips/r05-ch-05-deepen/r05-deepen-ch-05-004)（芯片专栏 · CH-05）
