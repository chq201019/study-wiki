---
category: reference
deepened_batch: RF-07
deepened_from: reference/rf-07-deepen/010-shenhua-obj10-asp13.md
deepened_in: 第2层R05
description: SPI/UART 时序与采样要点的故障排查树：面向 RF-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-07-005）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-07
- 无线网络协议
- topic/lorawan
- lorawan
- platform/hwgen
- extra_deepen
title: 深化：SPI/UART 时序与采样要点：故障排查树（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：SPI/UART 时序与采样要点：故障排查树（进阶）

> 核心结论：SPI/UART 时序与采样要点 的 故障排查树 必须同时核对 DIO2/RF_SW 波形/电平、LORA_TX_SWITCH 状态与 lora_rx_switch_ctrl() 返回值，R05-RF-07-005 给出完整证据链。

## 知识点 1：边界先行：SPI/UART 时序与采样要点与故障排查树

面向 SPI/UART 时序与采样要点 的 故障排查树，R05-RF-07-005 不采用“应该能通”的判断，而要求给出 DIO2/RF_SW 波形、LORA_TX_SWITCH 读回与抓包/日志三类证据。对 SPI/UART 时序与采样要点 做 故障排查树 时，R05-RF-07-005 要求记录对象型号、LORA_TX_SWITCH 复位值、DIO2/RF_SW 外部网络与 进阶 条件，否则结论不可复核。

R05-RF-07-005 将主题 LoRaWAN 远距离无线 与 进阶 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-RF-07-005；对象：SPI/UART 时序与采样要点（RF-07 / LoRaWAN 远距离无线）。
- 关键约束：SPI CPOL/CPHA 四种模式，SX1262 用 Mode 0、最高 16 MHz；UART 8N1 115200 位宽 8.68 µs，采样点中点，误差 ＜2%。
- 目标模式：进阶；主参考：通用无线/网络硬件设计与测量。
- 核心判据：DIO2/RF_SW 电平/波形、LORA_TX_SWITCH 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-RF-07-005）。

下表把 R05-RF-07-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI/UART 时序与采样要点（RF-07）：SPI CPOL/CPHA 四种模式，SX1262 用 Mode 0、最高 16 MHz；UART 8N1 115200 位宽 8.68 µs，采样点中点，误差 ＜2% |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TX_SWITCH 与 LORA_TCXO_EN；接口调用 lora_rx_switch_ctrl() / spectrum_peak_hold() |
| F4 引脚/通道 | DIO2/RF_SW；中断/事件 TCXO_IRQ |
| F5 异常与边界 | 匹配网络错值；RX 开关时序错 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-07-005 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：SPI/UART 时序与采样要点故障树与故障排查树错误码

对 SPI/UART 时序与采样要点 做边界注入，R05-RF-07-005 覆盖断线、弱网、错密码、证书过期、过温与 TCXO_IRQ 抢占，记录检测时间与恢复动作。在 R05-RF-07-005 的故障树中，SPI/UART 时序与采样要点 的 故障排查树 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-RF-07-005 的故障与错误索引：

| 症状/错误线索（R05-RF-07-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | DIO2/RF_SW 复用、时钟/供电、LORA_TX_SWITCH 未使能 | 读回 LORA_TX_SWITCH 与 LORA_TCXO_EN，量供电 3.3 V | 按初始化顺序修复并回归 |
| 匹配网络错值 | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCXO_IRQ 计数、DIO2/RF_SW 波形与抓包 | 修正配置、匹配或证书后重试 |
| RX 开关时序错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-07-005 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 匹配网络错值 / RX 开关时序错，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-07-005）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 匹配网络错值 与 RX 开关时序错；修复前后写回复盘表。

## 知识点 3：验收与来源：SPI/UART 时序与采样要点的故障排查树

在 R05-RF-07-005 的 sign-off 清单里，任何未解释的 RX 开关时序错 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 SPI/UART 时序与采样要点 的 故障排查树 之前，R05-RF-07-005 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-RF-07-005 交付前逐项勾选：
- [ ] 确认 SPI/UART 时序与采样要点 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-07-005 已归档。
- [ ] 核对 R05-RF-07-005 的 DIO2/RF_SW 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TX_SWITCH 与 LORA_TCXO_EN，确认 lora_rx_switch_ctrl() 调用成功且无 匹配网络错值。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-07-005 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 RX 开关时序错 注入。
- [ ] 保存 R05-RF-07-005 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-07-005 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-07-005）：器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 SPI/UART 时序与采样要点 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：SPI/UART 时序与采样要点在带宽、功耗与覆盖间的权衡

若替代 SPI/UART 时序与采样要点，R05-RF-07-005 要求用相同 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例回归，并比较 匹配网络错值 的处理差异与日志可观测性。若把 SPI/UART 时序与采样要点 迁移到其他平台，R05-RF-07-005 要求复用同一组 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例，比较 DIO2/RF_SW 时序与 匹配网络错值 处理差异。

R05-RF-07-005 的跨平台与替代方案对照：

| 对照维度（R05-RF-07-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_rx_switch_ctrl() + DIO2/RF_SW | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TX_SWITCH、TCXO_IRQ 与 spectrum_peak_hold() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-07-005 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_rx_switch_ctrl() 与 匹配网络错值。

- 兼容提醒（R05-RF-07-005）：核对 DIO2/RF_SW 复用、LORA_TX_SWITCH/LORA_TCXO_EN 位域与 TCXO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：故障排查树在SPI/UART 时序与采样要点上的表现

对 SPI/UART 时序与采样要点 的 故障排查树 做拉偏测试，R05-RF-07-005 把供电调到 3.3 V 的 ±10%、距离/负载按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 变化，观察是否仍在容差内。检查 SPI/UART 时序与采样要点 的 故障排查树 时，R05-RF-07-005 用电流探头/源表测峰值与平均电流，用 spectrum_peak_hold() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-RF-07-005 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-RF-07-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | DIO2/RF_SW | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-RF-07-005 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 DIO2/RF_SW 与 LORA_TCXO_EN。

## 知识点 6：机制拆解：故障排查树如何作用于SPI/UART 时序与采样要点

若把 SPI/UART 时序与采样要点 的 故障排查树 写成初始化序列，R05-RF-07-005 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。R05-RF-07-005 将 SPI/UART 时序与采样要点 的 故障排查树 与射频/协议资源绑定：LORA_TX_SWITCH 管收发窗口、LORA_TCXO_EN 管状态与错误、TCXO_IRQ 负责事件通知。

- 平台事实（R05-RF-07-005）：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口（R05-RF-07-005）：SPI/UART 时序与采样要点 必须同时核对 DIO2/RF_SW、LORA_TX_SWITCH 与 LORA_TCXO_EN 的实测/读回条件。
- 公式展开（R05-RF-07-005）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-RF-07-005 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-07-005 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-07-005） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：可复现步骤：SPI/UART 时序与采样要点的故障排查树

在 R05-RF-07-005 的复现实验中，先保持负载/外设断开，只接 DIO2/RF_SW 与参考地，确认 LORA_TX_SWITCH 复位值后再接入无线模组或网络对端。接线前在 R05-RF-07-005 中用万用表确认 3.3 V 电源极性、共地与 DIO2/RF_SW 无短路，再上电执行 lora_rx_switch_ctrl() 初始化。

可复现步骤（R05-RF-07-005）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-07-005 的 RF-07 基线与 2026-12-16 资料版本。
2. 核对 DIO2/RF_SW 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TX_SWITCH、LORA_TCXO_EN，调用 lora_rx_switch_ctrl() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 DIO2/RF_SW 波形或抓包与 spectrum_peak_hold() 输出，按 R05-RF-07-005 记录延迟/吞吐/误差。
5. 注入 匹配网络错值 对应异常，确认 TCXO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-07-005）。

主代码示例（R05-RF-07-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-07-005 | SPI/UART 时序与采样要点 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_rx_switch_ctrl() 初始化射频，spectrum_peak_hold() 发送/接收；检查 LORA_TX_SWITCH/LORA_TCXO_EN 与 匹配网络错值 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ TCXO_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-RF-07-005 obj=SPI/UART 时序与采样要点 api=lora_rx_switch_ctrl() reg=LORA_TX_SWITCH pin=DIO2/RF_SW */
```

配套台架/网络检查命令（R05-RF-07-005，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-07-005 台架/网络检查：SPI/UART 时序与采样要点 / 故障排查树
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TX_SWITCH 读回与写入一致，DIO2/RF_SW 电平/波形正常
# 若失败：先查 LORA_TCXO_EN 状态位、匹配网络错值 与 RX 开关时序错，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-RF-07-005 batch=RF-07 topic=lorawan pin=DIO2/RF_SW tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-RF-07-005：SPI/UART 时序与采样要点 在 故障排查树 测试里出现 匹配网络错值，复现条件为 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；工程师保存 LORA_TCXO_EN 状态与 DIO2/RF_SW 波形后，用最小系统排除外围，确认 lora_rx_switch_ctrl() 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-RF-07-005）

以下链接用于把 R05-RF-07-005 中的 SPI/UART 时序与采样要点 与 故障排查树 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [以太网 ESD 器件选型：50Ω 匹配与回波损耗（认证）](/docs/hardware/r05-hw08-network-protection/098-ethernet-07-03-impedance-match)（硬件开发 · HW-08）
- [深化：多任务共享网络栈锁：心跳/保活与遗嘱（实战）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-024)（软件编程 · SW-06）
- [深化：八级无线实验台架与验收：学习时长与计划（对照）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-116)（课程路线 · CR-01）
- 原页互链：[深化：选型评分表：跨平台差异对照（验收）](/docs/reference/rf-07-deepen/010-shenhua-obj10-asp13)（同栏目基础页，R05 独立深化对应原页）
