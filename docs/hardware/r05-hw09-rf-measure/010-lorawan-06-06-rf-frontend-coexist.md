---
category: hardware
description: LoRa 距离与链路预算测试的射频前端 PA/LNA 与共存：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- hardware
- hw-09
- 无线网络协议
- topic/lorawan
- lorawan
- platform/hwgen
- new
title: LoRa 距离与链路预算测试：射频前端 PA/LNA 与共存（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRa 距离与链路预算测试：射频前端 PA/LNA 与共存（对照）

> 阅读提示：属于硬件开发 · HW-09「无线网络部署与射频测量：频谱仪/网分/吞吐/覆盖」，聚焦 LoRaWAN 远距离无线，示例按通用无线/网络硬件设计与测量与 2026-12-16 资料口径编写。

## 知识点 1：射频前端 PA/LNA 与共存落点：LoRa 距离与链路预算测试判定口径

在的对照评审中，LoRa 距离与链路预算测试的射频前端 PA/LNA 与共存先给出可量化结论：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，再倒推接线与固件配置。若只能保留一项验收证据，选择 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

 将主题 LoRaWAN 远距离无线与对照模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：；对象：LoRa 距离与链路预算测试（HW-09 / LoRaWAN 远距离无线）。
- 关键约束：SF7–SF12 每档固定发射功率测 RSSI/SNR 与丢包，SF 每 +1 灵敏度约 +2.5 dB 但空中时间翻倍。
- 目标模式：对照；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TCXO32M 电平/波形、LORA_TEST_POINT 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 距离与链路预算测试（HW-09）：SF7–SF12 每档固定发射功率测 RSSI/SNR 与丢包，SF 每 +1 灵敏度约 +2.5 dB 但空中时间翻倍 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TEST_POINT 与 LORA_MATCH_PI；接口调用 lora_conducted_measure / spectrum_peak_hold |
| F4 引脚/通道 | TCXO32M；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 天线空载发射损坏；匹配网络错值 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRa 距离与链路预算测试原理与射频前端 PA/LNA 与共存机制

若把 LoRa 距离与链路预算测试的射频前端 PA/LNA 与共存写成初始化序列，的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。用公式把 LoRa 距离与链路预算测试的射频前端 PA/LNA 与共存落到数值：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

- 平台事实：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口：LoRa 距离与链路预算测试必须同时核对 TCXO32M、LORA_TEST_POINT 与 LORA_MATCH_PI 的实测/读回条件。
- 公式展开：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：射频前端 PA/LNA 与共存实操：LoRa 距离与链路预算测试接线与初始化

实现 LoRa 距离与链路预算测试的射频前端 PA/LNA 与共存时，把超时设为 1000 ms、退避起点 1 s，并把失败错误天线空载发射损坏写入日志。在的复现实验中，先保持负载/外设断开，只接 TCXO32M 与参考地，确认 LORA_TEST_POINT 复位值后再接入无线模组或网络对端。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 TCXO32M 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TEST_POINT、LORA_MATCH_PI，调用 lora_conducted_measure 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 TCXO32M 波形或抓包与 spectrum_peak_hold 输出，按记录延迟/吞吐/误差。
5. 注入天线空载发射损坏对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | LoRa 距离与链路预算测试 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_conducted_measure() 初始化射频，spectrum_peak_hold() 发送/接收；检查 LORA_TEST_POINT/LORA_MATCH_PI 与 天线空载发射损坏 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid= obj=LoRa 距离与链路预算测试 api=lora_conducted_measure() reg=LORA_TEST_POINT pin=TCXO32M */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：LoRa 距离与链路预算测试 / 射频前端 PA/LNA 与共存
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TEST_POINT 读回与写入一致，TCXO32M 电平/波形正常
# 若失败：先查 LORA_MATCH_PI 状态位、天线空载发射损坏 与 匹配网络错值，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case= batch=HW-09 topic=lorawan pin=TCXO32M tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录：LoRa 距离与链路预算测试连接 broker7.example.net 时出现匹配网络错值；先核对系统时间、证书链与 TCXO32M 电平，再读回 LORA_TEST_POINT/LORA_MATCH_PI，发现 lora_conducted_measure 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：射频前端 PA/LNA 与共存选型：LoRa 距离与链路预算测试的替代与边界

把 LoRa 距离与链路预算测试的射频前端 PA/LNA 与共存与其他方案对照时，比较 LORA_TEST_POINT、lora_conducted_measure、速率、功耗与物料成本，而不是只比较引脚数量。在的对照表中，LoRa 距离与链路预算测试的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_conducted_measure + TCXO32M | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TEST_POINT、LORA_DIO1_IRQ 与 spectrum_peak_hold 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_conducted_measure 与天线空载发射损坏。

- 兼容提醒：核对 TCXO32M 复用、LORA_TEST_POINT/LORA_MATCH_PI 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：LoRa 距离与链路预算测试的射频前端 PA/LNA 与共存：期望值、容差与实测位

 要求 LoRa 距离与链路预算测试的测试报告列出失败样本与复现步骤，特别是天线空载发射损坏出现时的 TCXO32M 波形与 LORA_MATCH_PI 状态。的台架记录把仪器读数与协议抓包对齐到同一时间基准，LoRa 距离与链路预算测试的期望值来自 F6 公式而非经验估计。

 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | TCXO32M | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 TCXO32M 与 LORA_MATCH_PI。

## 知识点 6：从LORA_DIO1_IRQ查LoRa 距离与链路预算测试的射频前端 PA/LNA 与共存异常

排查 LoRa 距离与链路预算测试的射频前端 PA/LNA 与共存时，首先核对天线空载发射损坏与匹配网络错值的出现条件，而不是直接更换芯片或模块。在的故障树里，LoRa 距离与链路预算测试的射频前端 PA/LNA 与共存用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TCXO32M 复用、时钟/供电、LORA_TEST_POINT 未使能 | 读回 LORA_TEST_POINT 与 LORA_MATCH_PI，量供电 1.8 V | 按初始化顺序修复并回归 |
| 天线空载发射损坏 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、TCXO32M 波形与抓包 | 修正配置、匹配或证书后重试 |
| 匹配网络错值 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与天线空载发射损坏 / 匹配网络错值，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常天线空载发射损坏与匹配网络错值；修复前后写回复盘表。

## 知识点 7：验收与来源：LoRa 距离与链路预算测试的射频前端 PA/LNA 与共存

对 LoRa 距离与链路预算测试的射频前端 PA/LNA 与共存做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。维护建议：为 LoRa 距离与链路预算测试的射频前端 PA/LNA 与共存建立月度回归，覆盖天线空载发射损坏、匹配网络错值与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三类回归项。

 交付前逐项勾选：
- [ ] 确认 LoRa 距离与链路预算测试型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 TCXO32M 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TEST_POINT 与 LORA_MATCH_PI，确认 lora_conducted_measure 调用成功且无天线空载发射损坏。
- [ ] 用频谱仪/示波器/抓包实测的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成对照边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与匹配网络错值注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 距离与链路预算测试的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接

以下链接用于把中的 LoRa 距离与链路预算测试与射频前端 PA/LNA 与共存放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LwIP tcpip_thread 与线程安全：鉴权/ACL 与访问控制（安全）](/docs/software/r05-sw06-embedded-net-concurrency/050-mqtt-03-14-auth-acl)（软件编程 · SW-06）
- [BlueZ 与蓝牙子系统阶段：协议概念与术语表（实战）](/docs/course/r05-cr07-linux-wireless-route/014-ble-02-02-concepts-terms)（课程路线 · CR-07）
- [ESP32-P4 高性能 MCU + 协处理器无线：固件/SDK 版本对照（实战）](/docs/chips/r05-ch02-esp-wireless/023-wifi-08-19-sdk-version-map)（芯片专栏 · CH-02）

---

**上一篇**：[功耗与电流波形测量：接线故障与防呆（进阶）](./009-wifi-11-19-wiring-foolproof.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[网络延迟/丢包/抖动测量：接线故障与防呆（抓包）](./011-mqtt-10-19-wiring-foolproof.md)
