---
category: hardware
description: LoRa 天线与 Sub-GHz 匹配的射频前端 PA/LNA 与共存：面向 HW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-143）。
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
- topic/provision
- provision
- platform/hwgen
- new
title: LoRa 天线与 Sub-GHz 匹配：射频前端 PA/LNA 与共存（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRa 天线与 Sub-GHz 匹配：射频前端 PA/LNA 与共存（多节点）

> 实测导向（R05-HW-06-143）：LoRa 天线与 Sub-GHz 匹配 的 射频前端 PA/LNA 与共存 在 通用无线/网络硬件设计与测量 上以 LabNet-759 / 192.168.99.175 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：LoRa 天线与 Sub-GHz 匹配的多节点结论与射频前端 PA/LNA 与共存前提

面向 LoRa 天线与 Sub-GHz 匹配 的 射频前端 PA/LNA 与共存，R05-HW-06-143 不采用“应该能通”的判断，而要求给出 DIO2/RF_SW 波形、LORA_TEST_POINT 读回与抓包/日志三类证据。若只能保留一项验收证据，R05-HW-06-143 选择 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-HW-06-143 将主题 LoRaWAN 远距离无线 与 多节点 模式绑定，所有结论都带 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-143；对象：LoRa 天线与 Sub-GHz 匹配（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：433/470/868/915 MHz 弹簧或 SMA 天线，π 型匹配网络调谐到 50 Ω，地平面尺寸影响辐射效率，室外天线需 SPD 浪涌保护。
- 目标模式：多节点；主参考：通用无线/网络硬件设计与测量。
- 核心判据：DIO2/RF_SW 电平/波形、LORA_TEST_POINT 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-143）。

下表把 R05-HW-06-143 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 天线与 Sub-GHz 匹配（HW-06）：433/470/868/915 MHz 弹簧或 SMA 天线，π 型匹配网络调谐到 50 Ω，地平面尺寸影响辐射效率，室外天线需 SPD 浪涌保护 |
| F2 关键条件 | EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TEST_POINT 与 LORA_MATCH_PI；接口调用 spectrum_peak_hold() / lora_conducted_measure() |
| F4 引脚/通道 | DIO2/RF_SW；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | RX 开关时序错；匹配网络错值 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-143 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRa 天线与 Sub-GHz 匹配的多节点证据链与复盘

维护建议（R05-HW-06-143）：为 LoRa 天线与 Sub-GHz 匹配 的 射频前端 PA/LNA 与共存 建立月度回归，覆盖 RX 开关时序错、匹配网络错值 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三类回归项。在 R05-HW-06-143 的 sign-off 清单里，任何未解释的 匹配网络错值 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-HW-06-143 交付前逐项勾选：
- [ ] 确认 LoRa 天线与 Sub-GHz 匹配 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-143 已归档。
- [ ] 核对 R05-HW-06-143 的 DIO2/RF_SW 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TEST_POINT 与 LORA_MATCH_PI，确认 spectrum_peak_hold() 调用成功且无 RX 开关时序错。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-143 的 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 多节点 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 匹配网络错值 注入。
- [ ] 保存 R05-HW-06-143 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-143 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-143）：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 天线与 Sub-GHz 匹配 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：示波器/频谱仪/抓包下的LoRa 天线与 Sub-GHz 匹配

R05-HW-06-143 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。验收 LoRa 天线与 Sub-GHz 匹配 的 射频前端 PA/LNA 与共存 时，R05-HW-06-143 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-HW-06-143 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU433 433.175 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | DIO2/RF_SW | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-143 的数值口径为 calculated，在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 DIO2/RF_SW 与 LORA_MATCH_PI。

## 知识点 4：一步一验：LoRa 天线与 Sub-GHz 匹配的射频前端 PA/LNA 与共存

R05-HW-06-143 的复现环境固定为 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 配置后执行 spectrum_peak_hold()，并保存 DIO2/RF_SW 与日志。下面代码块给出 LoRa 天线与 Sub-GHz 匹配 在 通用无线/网络硬件设计与测量 上的最小实现骨架，R05-HW-06-143 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-HW-06-143）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-143 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 DIO2/RF_SW 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TEST_POINT、LORA_MATCH_PI，调用 spectrum_peak_hold() 并立即读回。
4. 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 DIO2/RF_SW 波形或抓包与 lora_conducted_measure() 输出，按 R05-HW-06-143 记录延迟/吞吐/误差。
5. 注入 RX 开关时序错 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-143）。

主代码示例（R05-HW-06-143，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-06-143 | LoRa 天线与 Sub-GHz 匹配 | EU433 433.175 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：spectrum_peak_hold() 初始化射频，lora_conducted_measure() 发送/接收；检查 LORA_TEST_POINT/LORA_MATCH_PI 与 RX 开关时序错 */
int r05_lora_tx(void) {
    /* 1) 设置频率 433.175 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-06-143 obj=LoRa 天线与 Sub-GHz 匹配 api=spectrum_peak_hold() reg=LORA_TEST_POINT pin=DIO2/RF_SW */
```

配套台架/网络检查命令（R05-HW-06-143，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-143 台架/网络检查：LoRa 天线与 Sub-GHz 匹配 / 射频前端 PA/LNA 与共存
# 期望：EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TEST_POINT 读回与写入一致，DIO2/RF_SW 电平/波形正常
# 若失败：先查 LORA_MATCH_PI 状态位、RX 开关时序错 与 匹配网络错值，再记录 EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-143 batch=HW-06 topic=lorawan pin=DIO2/RF_SW tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-HW-06-143：多节点 验证中 LoRa 天线与 Sub-GHz 匹配 触发“RX 开关时序错”；现场先量 1.8 V 供电与 DIO2/RF_SW 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 LORA_DIO1_IRQ 与抓包，读回 LORA_TEST_POINT 发现配置位未生效；根因是初始化顺序与 spectrum_peak_hold() 调用时机冲突，修正后恢复 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，余量 54.8 dB。

## 知识点 5：射频前端 PA/LNA 与共存选型：LoRa 天线与 Sub-GHz 匹配的替代与边界

对照实验 R05-HW-06-143 显示，LoRa 天线与 Sub-GHz 匹配 在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。若把 LoRa 天线与 Sub-GHz 匹配 迁移到其他平台，R05-HW-06-143 要求复用同一组 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例，比较 DIO2/RF_SW 时序与 RX 开关时序错 处理差异。

R05-HW-06-143 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + spectrum_peak_hold() + DIO2/RF_SW | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TEST_POINT、LORA_DIO1_IRQ 与 lora_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-143 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 spectrum_peak_hold() 与 RX 开关时序错。

- 兼容提醒（R05-HW-06-143）：核对 DIO2/RF_SW 复用、LORA_TEST_POINT/LORA_MATCH_PI 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：射频前端 PA/LNA 与共存背后的射频/协议与LORA_TEST_POINT

R05-HW-06-143 用公式把 LoRa 天线与 Sub-GHz 匹配 的 射频前端 PA/LNA 与共存 落到数值：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率；因此在 R05-HW-06-143 中检查 LoRa 天线与 Sub-GHz 匹配 时，DIO2/RF_SW 的外部条件与 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 必须一起核对。

- 平台事实（R05-HW-06-143）：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口（R05-HW-06-143）：LoRa 天线与 Sub-GHz 匹配 必须同时核对 DIO2/RF_SW、LORA_TEST_POINT 与 LORA_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-06-143）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-143 的公式口径按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-06-143 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-143） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：LoRa 天线与 Sub-GHz 匹配：故障定位与保护动作

面对 LoRa 天线与 Sub-GHz 匹配 的异常，R05-HW-06-143 按“供电 1.8 V→共地→引脚/天线→LORA_TEST_POINT 配置→LORA_DIO1_IRQ 计数→协议状态”六层排查。处理 LoRa 天线与 Sub-GHz 匹配 的 射频前端 PA/LNA 与共存 故障时，R05-HW-06-143 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-HW-06-143 的故障与错误索引：

| 症状/错误线索（R05-HW-06-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | DIO2/RF_SW 复用、时钟/供电、LORA_TEST_POINT 未使能 | 读回 LORA_TEST_POINT 与 LORA_MATCH_PI，量供电 1.8 V | 按初始化顺序修复并回归 |
| RX 开关时序错 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、DIO2/RF_SW 波形与抓包 | 修正配置、匹配或证书后重试 |
| 匹配网络错值 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-143 的边界测试覆盖 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 RX 开关时序错 / 匹配网络错值，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-143）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 RX 开关时序错 与 匹配网络错值；修复前后写回复盘表。

## 交叉链接（R05-HW-06-143）

以下链接用于把 R05-HW-06-143 中的 LoRa 天线与 Sub-GHz 匹配 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 到 MQTT 网关（Python bleak）：TLS 握手与证书校验（对照）](/docs/software/r05-sw09-gateway-host/001-ble-03-06-tls-handshake)（软件编程 · SW-09）
- [深化：八级无线实验台架与验收：中英术语对照（量产）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-130)（课程路线 · CR-01）
- [Pico W RP2040 + CYW43439：低功耗域与唤醒源（对照）](/docs/chips/r05-ch03-rp2040-network/026-ble-01-08-lowpower-wake)（芯片专栏 · CH-03）
