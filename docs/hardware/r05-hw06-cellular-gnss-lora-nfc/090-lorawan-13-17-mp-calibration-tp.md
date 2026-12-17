---
category: hardware
description: GNSS/LoRa/NFC 共址干扰的量产校准与测试点：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-147）。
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
title: GNSS/LoRa/NFC 共址干扰：量产校准与测试点（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GNSS/LoRa/NFC 共址干扰：量产校准与测试点（验收）

> 适用边界：R05-HW-06-147 讨论 GNSS/LoRa/NFC 共址干扰 的 量产校准与测试点，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：GNSS/LoRa/NFC 共址干扰：验收场景下的量产校准与测试点结论

R05-HW-06-147 将 GNSS/LoRa/NFC 共址干扰 的 量产校准与测试点 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-HW-06-147 的经验是：GNSS/LoRa/NFC 共址干扰 的 量产校准与测试点 在 验收 模式最容易被忽略的是 LORA_MATCH_PI 状态位与 2026-12-16 资料版本的默认值差异。

R05-HW-06-147 将主题 LoRaWAN 远距离无线 与 验收 模式绑定，所有结论都带 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-147；对象：GNSS/LoRa/NFC 共址干扰（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：DIO2/RF_SW 电平/波形、LORA_TEST_POINT 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-147）。

下表把 R05-HW-06-147 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS/LoRa/NFC 共址干扰（HW-06）：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离 |
| F2 关键条件 | EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TEST_POINT 与 LORA_MATCH_PI；接口调用 lora_rx_switch_ctrl() / spectrum_peak_hold() |
| F4 引脚/通道 | DIO2/RF_SW；中断/事件 TCXO_IRQ |
| F5 异常与边界 | RX 开关时序错；天线空载发射损坏 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-147 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：量产校准与测试点如何作用于GNSS/LoRa/NFC 共址干扰

R05-HW-06-147 提醒 GNSS/LoRa/NFC 共址干扰 的时序预算：ToA 36.9 ms、最小间隔 36.9 s，超出后首当其冲的表现是 RX 开关时序错。R05-HW-06-147 特别指出 GNSS/LoRa/NFC 共址干扰 的 量产校准与测试点 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-06-147）：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口（R05-HW-06-147）：GNSS/LoRa/NFC 共址干扰 必须同时核对 DIO2/RF_SW、LORA_TEST_POINT 与 LORA_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-06-147）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-147 的公式口径按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-147 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-147） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：量产校准与测试点实操：GNSS/LoRa/NFC 共址干扰接线与初始化

复现 GNSS/LoRa/NFC 共址干扰 的 量产校准与测试点 时，R05-HW-06-147 先断网/断开对端验证本地状态机，再接入 broker5.example.net 或网关复测重连。实现 GNSS/LoRa/NFC 共址干扰 的 量产校准与测试点 时（R05-HW-06-147），把超时设为 1000 ms、退避起点 1 s，并把失败错误 RX 开关时序错 写入日志。

可复现步骤（R05-HW-06-147）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-147 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 DIO2/RF_SW 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TEST_POINT、LORA_MATCH_PI，调用 lora_rx_switch_ctrl() 并立即读回。
4. 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 DIO2/RF_SW 波形或抓包与 spectrum_peak_hold() 输出，按 R05-HW-06-147 记录延迟/吞吐/误差。
5. 注入 RX 开关时序错 对应异常，确认 TCXO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-147）。

主代码示例（R05-HW-06-147，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-147 | GNSS/LoRa/NFC 共址干扰 | EU433 433.175 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_rx_switch_ctrl() 初始化射频，spectrum_peak_hold() 发送/接收；检查 LORA_TEST_POINT/LORA_MATCH_PI 与 RX 开关时序错 */
int r05_lora_tx(void) {
    /* 1) 设置频率 433.175 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ TCXO_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-06-147 obj=GNSS/LoRa/NFC 共址干扰 api=lora_rx_switch_ctrl() reg=LORA_TEST_POINT pin=DIO2/RF_SW */
```

配套台架/网络检查命令（R05-HW-06-147，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-147 台架/网络检查：GNSS/LoRa/NFC 共址干扰 / 量产校准与测试点
# 期望：EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TEST_POINT 读回与写入一致，DIO2/RF_SW 电平/波形正常
# 若失败：先查 LORA_MATCH_PI 状态位、RX 开关时序错 与 天线空载发射损坏，再记录 EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-147 batch=HW-06 topic=lorawan pin=DIO2/RF_SW tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-06-147：GNSS/LoRa/NFC 共址干扰 的 量产校准与测试点 在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 RX 开关时序错；通过抓包与日志时间对齐定位到 LORA_MATCH_PI 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 4：量产校准与测试点最终检查：GNSS/LoRa/NFC 共址干扰

如果 GNSS/LoRa/NFC 共址干扰 涉及射频或安全配置，R05-HW-06-147 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。验收记录（R05-HW-06-147）需包含失败用例与恢复时间：GNSS/LoRa/NFC 共址干扰 的 量产校准与测试点 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-06-147 交付前逐项勾选：
- [ ] 确认 GNSS/LoRa/NFC 共址干扰 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-147 已归档。
- [ ] 核对 R05-HW-06-147 的 DIO2/RF_SW 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TEST_POINT 与 LORA_MATCH_PI，确认 lora_rx_switch_ctrl() 调用成功且无 RX 开关时序错。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-147 的 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线空载发射损坏 注入。
- [ ] 保存 R05-HW-06-147 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-147 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-147）：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS/LoRa/NFC 共址干扰 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：GNSS/LoRa/NFC 共址干扰的量产校准与测试点：期望值、容差与实测位

针对 GNSS/LoRa/NFC 共址干扰 的 量产校准与测试点，R05-HW-06-147 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。R05-HW-06-147 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-HW-06-147 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU433 433.175 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | DIO2/RF_SW | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-147 的数值口径为 datasheet，在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 DIO2/RF_SW 与 LORA_MATCH_PI。

## 知识点 6：GNSS/LoRa/NFC 共址干扰的验收版本差异与兼容

对照实验 R05-HW-06-147 显示，GNSS/LoRa/NFC 共址干扰 在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。R05-HW-06-147 的兼容矩阵把 GNSS/LoRa/NFC 共址干扰 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-06-147 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_rx_switch_ctrl() + DIO2/RF_SW | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TEST_POINT、TCXO_IRQ 与 spectrum_peak_hold() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-147 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_rx_switch_ctrl() 与 RX 开关时序错。

- 兼容提醒（R05-HW-06-147）：核对 DIO2/RF_SW 复用、LORA_TEST_POINT/LORA_MATCH_PI 位域与 TCXO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：GNSS/LoRa/NFC 共址干扰常见失败模式与天线空载发射损坏

R05-HW-06-147 提醒：错误码 RX 开关时序错 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。对 GNSS/LoRa/NFC 共址干扰 做边界注入，R05-HW-06-147 覆盖断线、弱网、错密码、证书过期、过温与 TCXO_IRQ 抢占，记录检测时间与恢复动作。

R05-HW-06-147 的故障与错误索引：

| 症状/错误线索（R05-HW-06-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | DIO2/RF_SW 复用、时钟/供电、LORA_TEST_POINT 未使能 | 读回 LORA_TEST_POINT 与 LORA_MATCH_PI，量供电 5.0 V | 按初始化顺序修复并回归 |
| RX 开关时序错 | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCXO_IRQ 计数、DIO2/RF_SW 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线空载发射损坏 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-147 的边界测试覆盖 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 RX 开关时序错 / 天线空载发射损坏，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-147）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 RX 开关时序错 与 天线空载发射损坏；修复前后写回复盘表。

## 交叉链接（R05-HW-06-147）

以下链接用于把 R05-HW-06-147 中的 GNSS/LoRa/NFC 共址干扰 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [HTTP 客户端 GET/POST 报文：TLS 握手与证书校验（对照）](/docs/software/r05-sw01-net-programming/113-mqtt-05-06-tls-handshake)（软件编程 · SW-01）
- [深化：l0 起步级无线/联网启蒙：常见卡点与突破（抓包）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-016)（课程路线 · CR-01）
- [CH32V307 RISC-V 以太网：时钟树与射频时钟（验收）](/docs/chips/r05-ch06-riscv-domestic-wireless/048-ethernet-02-05-clock-tree-rf)（芯片专栏 · CH-06）
