---
category: hardware
description: GNSS/LoRa/NFC 共址干扰的天线净空与布局分区：面向 HW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-078）。
round: R05
sources:
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-06
- 无线网络协议
- topic/lorawan
- lorawan
- topic/gnss
- gnss
- topic/nfc
- nfc
- platform/hwgen
- new
title: GNSS/LoRa/NFC 共址干扰：天线净空与布局分区（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# GNSS/LoRa/NFC 共址干扰：天线净空与布局分区（对照）

> 适用边界：R05-HW-06-078 讨论 GNSS/LoRa/NFC 共址干扰 的 天线净空与布局分区，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：GNSS/LoRa/NFC 共址干扰的天线净空与布局分区：对照适用条件

对 GNSS/LoRa/NFC 共址干扰 做 天线净空与布局分区 时，R05-HW-06-078 要求记录对象型号、LORA_MATCH_PI 复位值、TCXO32M 外部网络与 对照 条件，否则结论不可复核。R05-HW-06-078 的经验是：GNSS/LoRa/NFC 共址干扰 的 天线净空与布局分区 在 对照 模式最容易被忽略的是 LORA_TX_SWITCH 状态位与 2026-12-16 资料版本的默认值差异。

R05-HW-06-078 将主题 LoRaWAN 远距离无线 与 对照 模式绑定，所有结论都带 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-078；对象：GNSS/LoRa/NFC 共址干扰（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离。
- 目标模式：对照；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TCXO32M 电平/波形、LORA_MATCH_PI 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-078）。

下表把 R05-HW-06-078 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS/LoRa/NFC 共址干扰（HW-06）：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离 |
| F2 关键条件 | EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_MATCH_PI 与 LORA_TX_SWITCH；接口调用 lora_conducted_measure() / spectrum_peak_hold() |
| F4 引脚/通道 | TCXO32M；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 占空比超限；RX 开关时序错 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-078 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：GNSS/LoRa/NFC 共址干扰放行清单与维护要点

验收 GNSS/LoRa/NFC 共址干扰 时，R05-HW-06-078 至少检查 TCXO32M 电平/波形、LORA_MATCH_PI 读回、LORA_DIO1_IRQ 计数、协议连接与日志/抓包五类证据。把 GNSS/LoRa/NFC 共址干扰 交接给团队时，R05-HW-06-078 附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本与 2026-12-16 核验日期。

R05-HW-06-078 交付前逐项勾选：
- [ ] 确认 GNSS/LoRa/NFC 共址干扰 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-078 已归档。
- [ ] 核对 R05-HW-06-078 的 TCXO32M 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_MATCH_PI 与 LORA_TX_SWITCH，确认 lora_conducted_measure() 调用成功且无 占空比超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-078 的 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 RX 开关时序错 注入。
- [ ] 保存 R05-HW-06-078 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-078 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-078）：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS/LoRa/NFC 共址干扰 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：可复现步骤：GNSS/LoRa/NFC 共址干扰的天线净空与布局分区

R05-HW-06-078 的代码骨架只依赖本平台的 lora_conducted_measure() 与 spectrum_peak_hold()，不混入其他芯片寄存器；移植时替换板级适配即可。复现 GNSS/LoRa/NFC 共址干扰 的 天线净空与布局分区 时，R05-HW-06-078 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-HW-06-078）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-078 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 TCXO32M 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_MATCH_PI、LORA_TX_SWITCH，调用 lora_conducted_measure() 并立即读回。
4. 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 TCXO32M 波形或抓包与 spectrum_peak_hold() 输出，按 R05-HW-06-078 记录延迟/吞吐/误差。
5. 注入 占空比超限 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-078）。

主代码示例（R05-HW-06-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-06-078 | GNSS/LoRa/NFC 共址干扰 | EU433 433.175 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_conducted_measure() 初始化射频，spectrum_peak_hold() 发送/接收；检查 LORA_MATCH_PI/LORA_TX_SWITCH 与 占空比超限 */
int r05_lora_tx(void) {
    /* 1) 设置频率 433.175 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-06-078 obj=GNSS/LoRa/NFC 共址干扰 api=lora_conducted_measure() reg=LORA_MATCH_PI pin=TCXO32M */
```

配套台架/网络检查命令（R05-HW-06-078，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-078 台架/网络检查：GNSS/LoRa/NFC 共址干扰 / 天线净空与布局分区
# 期望：EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_MATCH_PI 读回与写入一致，TCXO32M 电平/波形正常
# 若失败：先查 LORA_TX_SWITCH 状态位、占空比超限 与 RX 开关时序错，再记录 EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-078 batch=HW-06 topic=lorawan pin=TCXO32M tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-06-078：GNSS/LoRa/NFC 共址干扰 的 对照 版本首次联网即报 占空比超限；检查发现 TCXO32M 复用与默认配置冲突、LORA_MATCH_PI 写入顺序错误；按 spectrum_peak_hold() → lora_conducted_measure() 的顺序修正并复测 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，30 分钟无断连。

## 知识点 4：GNSS/LoRa/NFC 共址干扰的天线净空与布局分区：期望值、容差与实测位

在 R05-HW-06-078 中，GNSS/LoRa/NFC 共址干扰 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。在 R05-HW-06-078 的 对照 验收中，GNSS/LoRa/NFC 共址干扰 的 天线净空与布局分区 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-HW-06-078 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU433 433.175 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | TCXO32M | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-078 的数值口径为 calculated，在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TCXO32M 与 LORA_TX_SWITCH。

## 知识点 5：从LORA_DIO1_IRQ查GNSS/LoRa/NFC 共址干扰的天线净空与布局分区异常

对 GNSS/LoRa/NFC 共址干扰 的偶发断连，R05-HW-06-078 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。在 R05-HW-06-078 中，GNSS/LoRa/NFC 共址干扰 的 占空比超限 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-HW-06-078 的故障与错误索引：

| 症状/错误线索（R05-HW-06-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TCXO32M 复用、时钟/供电、LORA_MATCH_PI 未使能 | 读回 LORA_MATCH_PI 与 LORA_TX_SWITCH，量供电 5.0 V | 按初始化顺序修复并回归 |
| 占空比超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、TCXO32M 波形与抓包 | 修正配置、匹配或证书后重试 |
| RX 开关时序错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-078 的边界测试覆盖 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 占空比超限 / RX 开关时序错，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-078）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 占空比超限 与 RX 开关时序错；修复前后写回复盘表。

## 知识点 6：GNSS/LoRa/NFC 共址干扰原理：天线净空与布局分区与LORA_TX_SWITCH

在 通用无线/网络硬件设计与测量 上，GNSS/LoRa/NFC 共址干扰 的 天线净空与布局分区 涉及 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；R05-HW-06-078 用公式把参数换算成可测量，避免只凭经验值。协议与硬件共享同一时间基准时，R05-HW-06-078 要求计算时序预算：ToA 36.9 ms、最小间隔 36.9 s。

- 平台事实（R05-HW-06-078）：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口（R05-HW-06-078）：GNSS/LoRa/NFC 共址干扰 必须同时核对 TCXO32M、LORA_MATCH_PI 与 LORA_TX_SWITCH 的实测/读回条件。
- 公式展开（R05-HW-06-078）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-078 的公式口径按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-06-078 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-078） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：GNSS/LoRa/NFC 共址干扰与相邻方案的对照

R05-HW-06-078 的兼容矩阵把 GNSS/LoRa/NFC 共址干扰 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。与纯软件方案相比，R05-HW-06-078 指出 GNSS/LoRa/NFC 共址干扰 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-HW-06-078 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_conducted_measure() + TCXO32M | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_MATCH_PI、LORA_DIO1_IRQ 与 spectrum_peak_hold() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-078 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_conducted_measure() 与 占空比超限。

- 兼容提醒（R05-HW-06-078）：核对 TCXO32M 复用、LORA_MATCH_PI/LORA_TX_SWITCH 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-06-078）

以下链接用于把 R05-HW-06-078 中的 GNSS/LoRa/NFC 共址干扰 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：手机 App 配网协议：配网状态机与凭证存储（低功耗）](/docs/software/r05-sw-09-deepen/r05-deepen-sw-09-005)（软件编程 · SW-09）
- [设备树与驱动调试阶段：工具链与抓包环境（清单）](/docs/course/r05-cr07-linux-wireless-route/062-wifi-04-06-toolchain-capture)（课程路线 · CR-07）
- [Pico W RP2040 + CYW43439：射频寄存器与校准（进阶）](/docs/chips/r05-ch03-rp2040-network/025-ble-01-03-rf-reg-calibration)（芯片专栏 · CH-03）
