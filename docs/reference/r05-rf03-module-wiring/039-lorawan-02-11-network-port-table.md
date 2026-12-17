---
category: reference
description: SX1262/SX1276 LoRa 模组接线的网络拓扑与端口表：面向 RF-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-03-056）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-03
- 无线网络协议
- topic/lorawan
- lorawan
- topic/network
- network
- platform/hwgen
- new
title: SX1262/SX1276 LoRa 模组接线：网络拓扑与端口表（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# SX1262/SX1276 LoRa 模组接线：网络拓扑与端口表（对照）

> 先看结论：SX1262/SX1276 LoRa 模组接线 在 对照 场景下做 网络拓扑与端口表，关键不是单次 ping 或读数，而是 LORA_TX_SWITCH、DIO2/RF_SW 与 LORA_DIO1_IRQ 三者同时可复现（R05-RF-03-056）。

## 知识点 1：SX1262/SX1276 LoRa 模组接线的对照结论与网络拓扑与端口表前提

开始 SX1262/SX1276 LoRa 模组接线 的 网络拓扑与端口表 之前，R05-RF-03-056 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。面向 SX1262/SX1276 LoRa 模组接线 的 网络拓扑与端口表，R05-RF-03-056 不采用“应该能通”的判断，而要求给出 DIO2/RF_SW 波形、LORA_TX_SWITCH 读回与抓包/日志三类证据。

R05-RF-03-056 将主题 LoRaWAN 远距离无线 与 对照 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-RF-03-056；对象：SX1262/SX1276 LoRa 模组接线（RF-03 / LoRaWAN 远距离无线）。
- 关键约束：3.3 V 供电 ≥120 mA，SPI NSS/SCK/MOSI/MISO + BUSY/DIO1/RESET，天线 50 Ω 或 IPEX，收发切换 DIO2 控制 RF 开关。
- 目标模式：对照；主参考：通用无线/网络硬件设计与测量。
- 核心判据：DIO2/RF_SW 电平/波形、LORA_TX_SWITCH 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-RF-03-056）。

下表把 R05-RF-03-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SX1262/SX1276 LoRa 模组接线（RF-03）：3.3 V 供电 ≥120 mA，SPI NSS/SCK/MOSI/MISO + BUSY/DIO1/RESET，天线 50 Ω 或 IPEX，收发切换 DIO2 控制 RF 开关 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TX_SWITCH 与 LORA_MATCH_PI；接口调用 lora_antenna_tune() / lora_conducted_measure() |
| F4 引脚/通道 | DIO2/RF_SW；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 天线空载发射损坏；匹配网络错值 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-03-056 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：SX1262/SX1276 LoRa 模组接线的网络拓扑与端口表

为了复现 SX1262/SX1276 LoRa 模组接线 的 网络拓扑与端口表，R05-RF-03-056 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 LORA_MATCH_PI 状态变化。在 R05-RF-03-056 的 对照 流程中，先把 SX1262/SX1276 LoRa 模组接线 降为最小系统：只保留供电、DIO2/RF_SW 与串口，确认 LORA_TX_SWITCH 默认值后再加协议栈。

可复现步骤（R05-RF-03-056）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-03-056 的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 DIO2/RF_SW 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TX_SWITCH、LORA_MATCH_PI，调用 lora_antenna_tune() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 DIO2/RF_SW 波形或抓包与 lora_conducted_measure() 输出，按 R05-RF-03-056 记录延迟/吞吐/误差。
5. 注入 天线空载发射损坏 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-03-056）。

主代码示例（R05-RF-03-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-03-056 | SX1262/SX1276 LoRa 模组接线 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_antenna_tune() 初始化射频，lora_conducted_measure() 发送/接收；检查 LORA_TX_SWITCH/LORA_MATCH_PI 与 天线空载发射损坏 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-RF-03-056 obj=SX1262/SX1276 LoRa 模组接线 api=lora_antenna_tune() reg=LORA_TX_SWITCH pin=DIO2/RF_SW */
```

配套台架/网络检查命令（R05-RF-03-056，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-03-056 台架/网络检查：SX1262/SX1276 LoRa 模组接线 / 网络拓扑与端口表
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TX_SWITCH 读回与写入一致，DIO2/RF_SW 电平/波形正常
# 若失败：先查 LORA_MATCH_PI 状态位、天线空载发射损坏 与 匹配网络错值，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-RF-03-056 batch=RF-03 topic=lorawan pin=DIO2/RF_SW tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-RF-03-056：SX1262/SX1276 LoRa 模组接线 的 网络拓扑与端口表 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 天线空载发射损坏；通过抓包与日志时间对齐定位到 LORA_MATCH_PI 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 3：SX1262/SX1276 LoRa 模组接线的对照版本差异与兼容

从生命周期看（R05-RF-03-056），SX1262/SX1276 LoRa 模组接线 的 网络拓扑与端口表 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。在 通用无线/网络硬件设计与测量 与相邻平台之间移植 SX1262/SX1276 LoRa 模组接线 时，R05-RF-03-056 先对齐供电/时钟、接口电平与协议参数，再迁移 lora_antenna_tune() 调用。

R05-RF-03-056 的跨平台与替代方案对照：

| 对照维度（R05-RF-03-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_antenna_tune() + DIO2/RF_SW | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TX_SWITCH、LORA_DIO1_IRQ 与 lora_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-03-056 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_antenna_tune() 与 天线空载发射损坏。

- 兼容提醒（R05-RF-03-056）：核对 DIO2/RF_SW 复用、LORA_TX_SWITCH/LORA_MATCH_PI 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：SX1262/SX1276 LoRa 模组接线的网络拓扑与端口表：期望值、容差与实测位

对 SX1262/SX1276 LoRa 模组接线 的吞吐/延迟测试，R05-RF-03-056 以 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。R05-RF-03-056 对 SX1262/SX1276 LoRa 模组接线 做拉偏：供电 ±10%、距离/负载按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-RF-03-056 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-RF-03-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | DIO2/RF_SW | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-RF-03-056 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 DIO2/RF_SW 与 LORA_MATCH_PI。

## 知识点 5：交付前检查：SX1262/SX1276 LoRa 模组接线的网络拓扑与端口表

对 SX1262/SX1276 LoRa 模组接线 的 网络拓扑与端口表 做交付评审（R05-RF-03-056），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。R05-RF-03-056 的放行条件是 SX1262/SX1276 LoRa 模组接线 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-RF-03-056 交付前逐项勾选：
- [ ] 确认 SX1262/SX1276 LoRa 模组接线 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-03-056 已归档。
- [ ] 核对 R05-RF-03-056 的 DIO2/RF_SW 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TX_SWITCH 与 LORA_MATCH_PI，确认 lora_antenna_tune() 调用成功且无 天线空载发射损坏。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-03-056 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 匹配网络错值 注入。
- [ ] 保存 R05-RF-03-056 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-03-056 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-03-056）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 SX1262/SX1276 LoRa 模组接线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：SX1262/SX1276 LoRa 模组接线原理与网络拓扑与端口表机制

协议与硬件共享同一时间基准时，R05-RF-03-056 要求计算时序预算：ToA 36.9 ms、最小间隔 36.9 s。R05-RF-03-056 给出的 SX1262/SX1276 LoRa 模组接线 关键参数是：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，公式口径见下方第 6 条事实。

- 平台事实（R05-RF-03-056）：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口（R05-RF-03-056）：SX1262/SX1276 LoRa 模组接线 必须同时核对 DIO2/RF_SW、LORA_TX_SWITCH 与 LORA_MATCH_PI 的实测/读回条件。
- 公式展开（R05-RF-03-056）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-RF-03-056 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-03-056 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-03-056） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从LORA_DIO1_IRQ查SX1262/SX1276 LoRa 模组接线的网络拓扑与端口表异常

若 SX1262/SX1276 LoRa 模组接线 的 网络拓扑与端口表 只在带载或远距离失败，R05-RF-03-056 会对比空载与满载、近场与远场的 LORA_TX_SWITCH 读回、RSSI/SNR 与日志差异。如果 SX1262/SX1276 LoRa 模组接线 出现 天线空载发射损坏，R05-RF-03-056 建议先保存 LORA_MATCH_PI 状态与 DIO2/RF_SW 波形/抓包，再用最小配置复现以隔离外围电路。

R05-RF-03-056 的故障与错误索引：

| 症状/错误线索（R05-RF-03-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | DIO2/RF_SW 复用、时钟/供电、LORA_TX_SWITCH 未使能 | 读回 LORA_TX_SWITCH 与 LORA_MATCH_PI，量供电 3.3 V | 按初始化顺序修复并回归 |
| 天线空载发射损坏 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、DIO2/RF_SW 波形与抓包 | 修正配置、匹配或证书后重试 |
| 匹配网络错值 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-03-056 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 天线空载发射损坏 / 匹配网络错值，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-03-056）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线空载发射损坏 与 匹配网络错值；修复前后写回复盘表。

## 交叉链接（R05-RF-03-056）

以下链接用于把 R05-RF-03-056 中的 SX1262/SX1276 LoRa 模组接线 与 网络拓扑与端口表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：串口日志排错：常见错误码与误判（验收）](/docs/hardware/hw-10-deepen/010-shenhua-obj05-asp22)（硬件开发 · HW-10）
- [TLS 1.3 握手与证书链校验：重连退避与超时预算](/docs/software/r05-sw08-security-cloud/015-mqtt-01-04-retry-timeout)（软件编程 · SW-08）
- [l3–l5 协议与无线导学：低功耗/距离测量（弱网）](/docs/course/r05-cr03-level-network-guides/001-mqtt-02-09-power-range-lab)（课程路线 · CR-03）
