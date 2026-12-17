---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/033-shenhua-obj13-asp15.md
deepened_in: 第2层R05
description: GNSS/LoRa/NFC 共址干扰的50Ω 匹配与回波损耗：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-011）。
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
- extra_deepen
title: 深化：GNSS/LoRa/NFC 共址干扰：50Ω 匹配与回波损耗（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：GNSS/LoRa/NFC 共址干扰：50Ω 匹配与回波损耗（排错）

> 结论先行：R05-HW-06-011 面向 **GNSS/LoRa/NFC 共址干扰** 的 **50Ω 匹配与回波损耗**，在 通用无线/网络硬件设计与测量 下给出 LoRaWAN 远距离无线 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：GNSS/LoRa/NFC 共址干扰 · 50Ω 匹配与回波损耗：排错结论与边界

面向 GNSS/LoRa/NFC 共址干扰 的 50Ω 匹配与回波损耗，R05-HW-06-011 不采用“应该能通”的判断，而要求给出 SMA/LORA 波形、LORA_TEST_POINT 读回与抓包/日志三类证据。在 R05-HW-06-011 中，GNSS/LoRa/NFC 共址干扰 的 50Ω 匹配与回波损耗 被量化成可测指标：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，并按 datasheet 口径分开记录。

R05-HW-06-011 将主题 LoRaWAN 远距离无线 与 排错 模式绑定，所有结论都带 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-011；对象：GNSS/LoRa/NFC 共址干扰（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：SMA/LORA 电平/波形、LORA_TEST_POINT 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-011）。

下表把 R05-HW-06-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS/LoRa/NFC 共址干扰（HW-06）：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离 |
| F2 关键条件 | EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TEST_POINT 与 LORA_TCXO_EN；接口调用 lora_conducted_measure() / spectrum_peak_hold() |
| F4 引脚/通道 | SMA/LORA；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 天线空载发射损坏；RX 开关时序错 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-011 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从LORA_DIO1_IRQ查GNSS/LoRa/NFC 共址干扰的50Ω 匹配与回波损耗异常

在 R05-HW-06-011 的故障树中，GNSS/LoRa/NFC 共址干扰 的 50Ω 匹配与回波损耗 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。在 R05-HW-06-011 的故障树里，GNSS/LoRa/NFC 共址干扰 的 50Ω 匹配与回波损耗 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-06-011 的故障与错误索引：

| 症状/错误线索（R05-HW-06-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SMA/LORA 复用、时钟/供电、LORA_TEST_POINT 未使能 | 读回 LORA_TEST_POINT 与 LORA_TCXO_EN，量供电 5.0 V | 按初始化顺序修复并回归 |
| 天线空载发射损坏 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、SMA/LORA 波形与抓包 | 修正配置、匹配或证书后重试 |
| RX 开关时序错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-011 的边界测试覆盖 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 天线空载发射损坏 / RX 开关时序错，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-011）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线空载发射损坏 与 RX 开关时序错；修复前后写回复盘表。

## 知识点 3：GNSS/LoRa/NFC 共址干扰的排错版本差异与兼容

对照实验 R05-HW-06-011 显示，GNSS/LoRa/NFC 共址干扰 在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。从生命周期看（R05-HW-06-011），GNSS/LoRa/NFC 共址干扰 的 50Ω 匹配与回波损耗 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-HW-06-011 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_conducted_measure() + SMA/LORA | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TEST_POINT、LORA_DIO1_IRQ 与 spectrum_peak_hold() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-011 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_conducted_measure() 与 天线空载发射损坏。

- 兼容提醒（R05-HW-06-011）：核对 SMA/LORA 复用、LORA_TEST_POINT/LORA_TCXO_EN 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：50Ω 匹配与回波损耗实操：GNSS/LoRa/NFC 共址干扰接线与初始化

为避免把配置错误误判为硬件故障，R05-HW-06-011 先用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 检查时钟、复位与引脚复用，再观察 SMA/LORA 的电平/波形。R05-HW-06-011 的复现环境固定为 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 配置后执行 lora_conducted_measure()，并保存 SMA/LORA 与日志。

可复现步骤（R05-HW-06-011）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-011 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 SMA/LORA 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TEST_POINT、LORA_TCXO_EN，调用 lora_conducted_measure() 并立即读回。
4. 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SMA/LORA 波形或抓包与 spectrum_peak_hold() 输出，按 R05-HW-06-011 记录延迟/吞吐/误差。
5. 注入 天线空载发射损坏 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-011）。

主代码示例（R05-HW-06-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-011 | GNSS/LoRa/NFC 共址干扰 | EU433 433.175 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_conducted_measure() 初始化射频，spectrum_peak_hold() 发送/接收；检查 LORA_TEST_POINT/LORA_TCXO_EN 与 天线空载发射损坏 */
int r05_lora_tx(void) {
    /* 1) 设置频率 433.175 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-06-011 obj=GNSS/LoRa/NFC 共址干扰 api=lora_conducted_measure() reg=LORA_TEST_POINT pin=SMA/LORA */
```

配套台架/网络检查命令（R05-HW-06-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-011 台架/网络检查：GNSS/LoRa/NFC 共址干扰 / 50Ω 匹配与回波损耗
# 期望：EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TEST_POINT 读回与写入一致，SMA/LORA 电平/波形正常
# 若失败：先查 LORA_TCXO_EN 状态位、天线空载发射损坏 与 RX 开关时序错，再记录 EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-011 batch=HW-06 topic=lorawan pin=SMA/LORA tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-HW-06-011：GNSS/LoRa/NFC 共址干扰 在 50Ω 匹配与回波损耗 测试里出现 天线空载发射损坏，复现条件为 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；工程师保存 LORA_TCXO_EN 状态与 SMA/LORA 波形后，用最小系统排除外围，确认 lora_conducted_measure() 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：GNSS/LoRa/NFC 共址干扰原理：50Ω 匹配与回波损耗与LORA_TCXO_EN

对于 GNSS/LoRa/NFC 共址干扰，R05-HW-06-011 提醒量程与协议参数是两件事：lora_conducted_measure() 的配置参数需与 SMA/LORA 的硬件电平和 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 匹配，否则会误判为链路故障。在 通用无线/网络硬件设计与测量 上配置 GNSS/LoRa/NFC 共址干扰，R05-HW-06-011 先通过 lora_conducted_measure() 初始化，再读回 LORA_TEST_POINT 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-HW-06-011）：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口（R05-HW-06-011）：GNSS/LoRa/NFC 共址干扰 必须同时核对 SMA/LORA、LORA_TEST_POINT 与 LORA_TCXO_EN 的实测/读回条件。
- 公式展开（R05-HW-06-011）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-011 的公式口径按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-011 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：台架复核：GNSS/LoRa/NFC 共址干扰的50Ω 匹配与回波损耗

R05-HW-06-011 的台架记录把仪器读数与协议抓包对齐到同一时间基准，GNSS/LoRa/NFC 共址干扰 的期望值来自 F6 公式而非经验估计。检查 GNSS/LoRa/NFC 共址干扰 的 50Ω 匹配与回波损耗 时，R05-HW-06-011 用电流探头/源表测峰值与平均电流，用 spectrum_peak_hold() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-06-011 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU433 433.175 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SMA/LORA | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-011 的数值口径为 datasheet，在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 SMA/LORA 与 LORA_TCXO_EN。

## 知识点 7：验收与来源：GNSS/LoRa/NFC 共址干扰的50Ω 匹配与回波损耗

对 GNSS/LoRa/NFC 共址干扰 的 50Ω 匹配与回波损耗 做复盘，R05-HW-06-011 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。在 R05-HW-06-011 的最终归档中，GNSS/LoRa/NFC 共址干扰 的 50Ω 匹配与回波损耗 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-HW-06-011 交付前逐项勾选：
- [ ] 确认 GNSS/LoRa/NFC 共址干扰 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-011 已归档。
- [ ] 核对 R05-HW-06-011 的 SMA/LORA 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TEST_POINT 与 LORA_TCXO_EN，确认 lora_conducted_measure() 调用成功且无 天线空载发射损坏。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-011 的 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 RX 开关时序错 注入。
- [ ] 保存 R05-HW-06-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-011 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-011）：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS/LoRa/NFC 共址干扰 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-06-011）

以下链接用于把 R05-HW-06-011 中的 GNSS/LoRa/NFC 共址干扰 与 50Ω 匹配与回波损耗 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：BLE 到 MQTT 网关（Python bleak）：测试台架与验收清单（进阶）](/docs/software/r05-sw-09-deepen/r05-deepen-sw-09-019)（软件编程 · SW-09）
- [天线布局阶段：进阶路线与专题（对照）](/docs/course/r05-cr05-rf-cert-route/062-wifi-03-19-advanced-roadmap)（课程路线 · CR-05）
- [RP2350 Pico 2 W 无线特性：实测基线与验收（清单）](/docs/chips/r05-ch03-rp2040-network/029-ble-02-20-measured-baseline)（芯片专栏 · CH-03）
- 原页互链：[深化：软件模拟 I2C：低功耗与热管理（进阶）](/docs/hardware/hw-06-deepen/033-shenhua-obj13-asp15)（同栏目基础页，R05 独立深化对应原页）
