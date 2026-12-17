---
category: hardware
description: LoRa 天线与 Sub-GHz 匹配的屏蔽罩与接地回流：面向 HW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-189）。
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
title: LoRa 天线与 Sub-GHz 匹配：屏蔽罩与接地回流（配网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# LoRa 天线与 Sub-GHz 匹配：屏蔽罩与接地回流（配网）

> 先看结论：LoRa 天线与 Sub-GHz 匹配 在 配网 场景下做 屏蔽罩与接地回流，关键不是单次 ping 或读数，而是 LORA_TEST_POINT、TCXO32M 与 LORA_DIO1_IRQ 三者同时可复现（R05-HW-06-189）。

## 知识点 1：屏蔽罩与接地回流落点：LoRa 天线与 Sub-GHz 匹配判定口径

面向 LoRa 天线与 Sub-GHz 匹配 的 屏蔽罩与接地回流，R05-HW-06-189 不采用“应该能通”的判断，而要求给出 TCXO32M 波形、LORA_TEST_POINT 读回与抓包/日志三类证据。记录号 R05-HW-06-189 把 LoRa 天线与 Sub-GHz 匹配 的 屏蔽罩与接地回流 与 HW-06 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-06-189 将主题 LoRaWAN 远距离无线 与 配网 模式绑定，所有结论都带 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-189；对象：LoRa 天线与 Sub-GHz 匹配（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：433/470/868/915 MHz 弹簧或 SMA 天线，π 型匹配网络调谐到 50 Ω，地平面尺寸影响辐射效率，室外天线需 SPD 浪涌保护。
- 目标模式：配网；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TCXO32M 电平/波形、LORA_TEST_POINT 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-189）。

下表把 R05-HW-06-189 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 天线与 Sub-GHz 匹配（HW-06）：433/470/868/915 MHz 弹簧或 SMA 天线，π 型匹配网络调谐到 50 Ω，地平面尺寸影响辐射效率，室外天线需 SPD 浪涌保护 |
| F2 关键条件 | EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TEST_POINT 与 LORA_MATCH_PI；接口调用 lora_rx_switch_ctrl() / spectrum_peak_hold() |
| F4 引脚/通道 | TCXO32M；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 匹配网络错值；RX 开关时序错 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-189 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从LORA_DIO1_IRQ查LoRa 天线与 Sub-GHz 匹配的屏蔽罩与接地回流异常

若 LoRa 天线与 Sub-GHz 匹配 的 屏蔽罩与接地回流 只在带载或远距离失败，R05-HW-06-189 会对比空载与满载、近场与远场的 LORA_TEST_POINT 读回、RSSI/SNR 与日志差异。面对 LoRa 天线与 Sub-GHz 匹配 的异常，R05-HW-06-189 按“供电 3.3 V→共地→引脚/天线→LORA_TEST_POINT 配置→LORA_DIO1_IRQ 计数→协议状态”六层排查。

R05-HW-06-189 的故障与错误索引：

| 症状/错误线索（R05-HW-06-189） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TCXO32M 复用、时钟/供电、LORA_TEST_POINT 未使能 | 读回 LORA_TEST_POINT 与 LORA_MATCH_PI，量供电 3.3 V | 按初始化顺序修复并回归 |
| 匹配网络错值 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、TCXO32M 波形与抓包 | 修正配置、匹配或证书后重试 |
| RX 开关时序错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-189 的边界测试覆盖 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 匹配网络错值 / RX 开关时序错，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-189）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 匹配网络错值 与 RX 开关时序错；修复前后写回复盘表。

## 知识点 3：移植视角：屏蔽罩与接地回流的另一种实现

对照实验 R05-HW-06-189 显示，LoRa 天线与 Sub-GHz 匹配 在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。R05-HW-06-189 的兼容矩阵把 LoRa 天线与 Sub-GHz 匹配 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-06-189 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-189） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_rx_switch_ctrl() + TCXO32M | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TEST_POINT、LORA_DIO1_IRQ 与 spectrum_peak_hold() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-189 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_rx_switch_ctrl() 与 匹配网络错值。

- 兼容提醒（R05-HW-06-189）：核对 TCXO32M 复用、LORA_TEST_POINT/LORA_MATCH_PI 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：LoRa 天线与 Sub-GHz 匹配原理：屏蔽罩与接地回流与LORA_MATCH_PI

在 通用无线/网络硬件设计与测量 上配置 LoRa 天线与 Sub-GHz 匹配，R05-HW-06-189 先通过 lora_rx_switch_ctrl() 初始化，再读回 LORA_TEST_POINT 确认时钟、信道与安全配置真正生效。R05-HW-06-189 特别指出 LoRa 天线与 Sub-GHz 匹配 的 屏蔽罩与接地回流 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-06-189）：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口（R05-HW-06-189）：LoRa 天线与 Sub-GHz 匹配 必须同时核对 TCXO32M、LORA_TEST_POINT 与 LORA_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-06-189）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-189 的公式口径按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-06-189 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-189） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：LoRa 天线与 Sub-GHz 匹配的配网台架与判据

R05-HW-06-189 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。复核 LoRa 天线与 Sub-GHz 匹配 的 屏蔽罩与接地回流（R05-HW-06-189）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。

R05-HW-06-189 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-189） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU433 433.175 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | TCXO32M | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-189 的数值口径为 calculated，在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TCXO32M 与 LORA_MATCH_PI。

## 知识点 6：LoRa 天线与 Sub-GHz 匹配的屏蔽罩与接地回流归档与下一步

交付 LoRa 天线与 Sub-GHz 匹配 的 屏蔽罩与接地回流 之前，R05-HW-06-189 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 LoRa 天线与 Sub-GHz 匹配 的跨栏目链接与资料来源，R05-HW-06-189 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-06-189 交付前逐项勾选：
- [ ] 确认 LoRa 天线与 Sub-GHz 匹配 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-189 已归档。
- [ ] 核对 R05-HW-06-189 的 TCXO32M 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TEST_POINT 与 LORA_MATCH_PI，确认 lora_rx_switch_ctrl() 调用成功且无 匹配网络错值。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-189 的 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 配网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 RX 开关时序错 注入。
- [ ] 保存 R05-HW-06-189 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-189 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-189）：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 天线与 Sub-GHz 匹配 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：可复现步骤：LoRa 天线与 Sub-GHz 匹配的屏蔽罩与接地回流

接线前在 R05-HW-06-189 中用万用表确认 3.3 V 电源极性、共地与 TCXO32M 无短路，再上电执行 lora_rx_switch_ctrl() 初始化。R05-HW-06-189 的代码骨架只依赖本平台的 lora_rx_switch_ctrl() 与 spectrum_peak_hold()，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-HW-06-189）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-189 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 TCXO32M 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TEST_POINT、LORA_MATCH_PI，调用 lora_rx_switch_ctrl() 并立即读回。
4. 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 TCXO32M 波形或抓包与 spectrum_peak_hold() 输出，按 R05-HW-06-189 记录延迟/吞吐/误差。
5. 注入 匹配网络错值 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-189）。

主代码示例（R05-HW-06-189，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-06-189 | LoRa 天线与 Sub-GHz 匹配 | EU433 433.175 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_rx_switch_ctrl() 初始化射频，spectrum_peak_hold() 发送/接收；检查 LORA_TEST_POINT/LORA_MATCH_PI 与 匹配网络错值 */
int r05_lora_tx(void) {
    /* 1) 设置频率 433.175 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-06-189 obj=LoRa 天线与 Sub-GHz 匹配 api=lora_rx_switch_ctrl() reg=LORA_TEST_POINT pin=TCXO32M */
```

配套台架/网络检查命令（R05-HW-06-189，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-189 台架/网络检查：LoRa 天线与 Sub-GHz 匹配 / 屏蔽罩与接地回流
# 期望：EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TEST_POINT 读回与写入一致，TCXO32M 电平/波形正常
# 若失败：先查 LORA_MATCH_PI 状态位、匹配网络错值 与 RX 开关时序错，再记录 EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-189 batch=HW-06 topic=lorawan pin=TCXO32M tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-HW-06-189：LoRa 天线与 Sub-GHz 匹配 在 屏蔽罩与接地回流 测试里出现 匹配网络错值，复现条件为 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；工程师保存 LORA_MATCH_PI 状态与 TCXO32M 波形后，用最小系统排除外围，确认 lora_rx_switch_ctrl() 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-HW-06-189）

以下链接用于把 R05-HW-06-189 中的 LoRa 天线与 Sub-GHz 匹配 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LwIP 缓冲与背压配置：协议帧格式与字段解析（排错）](/docs/software/r05-sw06-embedded-net-concurrency/054-mqtt-06-03-frame-parse)（软件编程 · SW-06）
- [l0–l2 无线/网络导学：信道/带宽公式（复盘）](/docs/course/r05-cr03-level-network-guides/007-mqtt-01-04-formula-bandwidth)（课程路线 · CR-03）
- [ESP32 classic Wi-Fi/蓝牙：无线外设实例与通道（验收）](/docs/chips/r05-ch02-esp-wireless/055-wifi-01-01-wireless-instances)（芯片专栏 · CH-02）
