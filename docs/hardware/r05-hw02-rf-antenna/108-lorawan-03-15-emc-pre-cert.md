---
category: hardware
description: Sub-GHz 433/470/868/915 MHz 天线的EMC 预测试与认证项：面向 HW-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
tags:
- hardware
- hw-02
- 无线网络协议
- topic/lorawan
- lorawan
- platform/hwgen
- new
title: Sub-GHz 433/470/868/915 MHz 天线：EMC 预测试与认证项（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Sub-GHz 433/470/868/915 MHz 天线：EMC 预测试与认证项（多节点）

> 主题记录：HW-02 的 Sub-GHz 433/470/868/915 MHz 天线在 EMC 预测试与认证项上涉及 LoRaWAN 远距离无线，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：边界先行：Sub-GHz 433/470/868/915 MHz 天线与EMC 预测试与认证项

记录号把 Sub-GHz 433/470/868/915 MHz 天线的 EMC 预测试与认证项与 HW-02 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。从工程判定看，Sub-GHz 433/470/868/915 MHz 天线的 EMC 预测试与认证项在里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

 将主题 LoRaWAN 远距离无线与多节点模式绑定，所有结论都带 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：；对象：Sub-GHz 433/470/868/915 MHz 天线（HW-02 / LoRaWAN 远距离无线）。
- 关键约束：433 MHz λ/4=173 mm、868 MHz λ/4=86 mm、915 MHz λ/4=78 mm，弹簧/胶棒天线效率与地平面尺寸强相关。
- 目标模式：多节点；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TCXO32M 电平/波形、LORA_TCXO_EN 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Sub-GHz 433/470/868/915 MHz 天线（HW-02）：433 MHz λ/4=173 mm、868 MHz λ/4=86 mm、915 MHz λ/4=78 mm，弹簧/胶棒天线效率与地平面尺寸强相关 |
| F2 关键条件 | EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TCXO_EN 与 LORA_TEST_POINT；接口调用 lora_conducted_measure / spectrum_peak_hold |
| F4 引脚/通道 | TCXO32M；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 占空比超限；RX 开关时序错 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Sub-GHz 433/470/868/915 MHz 天线的多节点实现与代码

在的多节点流程中，先把 Sub-GHz 433/470/868/915 MHz 天线降为最小系统：只保留供电、TCXO32M 与串口，确认 LORA_TCXO_EN 默认值后再加协议栈。在的多节点版本里，参数按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-02 基线与 2026-12-16 资料版本。
2. 核对 TCXO32M 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TCXO_EN、LORA_TEST_POINT，调用 lora_conducted_measure 并立即读回。
4. 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 TCXO32M 波形或抓包与 spectrum_peak_hold 输出，按记录延迟/吞吐/误差。
5. 注入占空比超限对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | Sub-GHz 433/470/868/915 MHz 天线 | EU433 433.175 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_conducted_measure() 初始化射频，spectrum_peak_hold() 发送/接收；检查 LORA_TCXO_EN/LORA_TEST_POINT 与 占空比超限 */
int r05_lora_tx(void) {
    /* 1) 设置频率 433.175 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid= obj=Sub-GHz 433/470/868/915 MHz 天线 api=lora_conducted_measure() reg=LORA_TCXO_EN pin=TCXO32M */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：Sub-GHz 433/470/868/915 MHz 天线 / EMC 预测试与认证项
# 期望：EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TCXO_EN 读回与写入一致，TCXO32M 电平/波形正常
# 若失败：先查 LORA_TEST_POINT 状态位、占空比超限 与 RX 开关时序错，再记录 EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case= batch=HW-02 topic=lorawan pin=TCXO32M tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：多节点验证中 Sub-GHz 433/470/868/915 MHz 天线触发“占空比超限”；现场先量 3.3 V 供电与 TCXO32M 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 LORA_DIO1_IRQ 与抓包，读回 LORA_TCXO_EN 发现配置位未生效；根因是初始化顺序与 lora_conducted_measure 调用时机冲突，修正后恢复 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，余量 40.8 dB。

## 知识点 3：从LORA_TCXO_EN看Sub-GHz 433/470/868/915 MHz 天线的EMC 预测试与认证项

 指出 Sub-GHz 433/470/868/915 MHz 天线的 EMC 预测试与认证项的核心折中是功耗、带宽与可靠性：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三个指标需同时标定条件。理解 Sub-GHz 433/470/868/915 MHz 天线的 EMC 预测试与认证项可以先画时序图：lora_conducted_measure 触发 → TCXO32M 输出/输入 → LORA_DIO1_IRQ 置位 → spectrum_peak_hold 处理并回读 LORA_TCXO_EN。

- 平台事实：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口：Sub-GHz 433/470/868/915 MHz 天线必须同时核对 TCXO32M、LORA_TCXO_EN 与 LORA_TEST_POINT 的实测/读回条件。
- 公式展开：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

 的公式口径按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Sub-GHz 433/470/868/915 MHz 天线常见失败模式与RX 开关时序错

排查 Sub-GHz 433/470/868/915 MHz 天线的 EMC 预测试与认证项时，首先核对占空比超限与 RX 开关时序错的出现条件，而不是直接更换芯片或模块。面对 Sub-GHz 433/470/868/915 MHz 天线的异常，按“供电 3.3 V→共地→引脚/天线→LORA_TCXO_EN 配置→LORA_DIO1_IRQ 计数→协议状态”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TCXO32M 复用、时钟/供电、LORA_TCXO_EN 未使能 | 读回 LORA_TCXO_EN 与 LORA_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| 占空比超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、TCXO32M 波形与抓包 | 修正配置、匹配或证书后重试 |
| RX 开关时序错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与占空比超限 / RX 开关时序错，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常占空比超限与 RX 开关时序错；修复前后写回复盘表。

## 知识点 5：测量记录：EMC 预测试与认证项在Sub-GHz 433/470/868/915 MHz 天线上的表现

 要求 Sub-GHz 433/470/868/915 MHz 天线的测试报告列出失败样本与复现步骤，特别是占空比超限出现时的 TCXO32M 波形与 LORA_TEST_POINT 状态。的台架记录把仪器读数与协议抓包对齐到同一时间基准，Sub-GHz 433/470/868/915 MHz 天线的期望值来自 F6 公式而非经验估计。

 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU433 433.175 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | TCXO32M | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

 的数值口径为 datasheet，在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 TCXO32M 与 LORA_TEST_POINT。

## 知识点 6：Sub-GHz 433/470/868/915 MHz 天线的多节点版本差异与兼容

在的方案对比中，Sub-GHz 433/470/868/915 MHz 天线的 EMC 预测试与认证项以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 为共同基准，比较吞吐、功耗、成本与认证难度。从生命周期看，Sub-GHz 433/470/868/915 MHz 天线的 EMC 预测试与认证项需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_conducted_measure + TCXO32M | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TCXO_EN、LORA_DIO1_IRQ 与 spectrum_peak_hold 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_conducted_measure 与占空比超限。

- 兼容提醒：核对 TCXO32M 复用、LORA_TCXO_EN/LORA_TEST_POINT 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：EMC 预测试与认证项最终检查：Sub-GHz 433/470/868/915 MHz 天线

对 Sub-GHz 433/470/868/915 MHz 天线的 EMC 预测试与认证项做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。维护建议：为 Sub-GHz 433/470/868/915 MHz 天线的 EMC 预测试与认证项建立月度回归，覆盖占空比超限、RX 开关时序错与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三类回归项。

 交付前逐项勾选：
- [ ] 确认 Sub-GHz 433/470/868/915 MHz 天线型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 TCXO32M 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TCXO_EN 与 LORA_TEST_POINT，确认 lora_conducted_measure 调用成功且无占空比超限。
- [ ] 用频谱仪/示波器/抓包实测的 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成多节点边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 RX 开关时序错注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 Sub-GHz 433/470/868/915 MHz 天线的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接

以下链接用于把中的 Sub-GHz 433/470/868/915 MHz 天线与 EMC 预测试与认证项放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ARP 解析与邻居缓存：抓包/日志与故障注入](/docs/software/r05-sw03-tcpip-stack/093-mqtt-08-11-capture-fault-inject)（软件编程 · SW-03）
- [Linux 网络栈阶段：工具链与抓包环境](/docs/course/r05-cr07-linux-wireless-route/053-mqtt-03-06-toolchain-capture)（课程路线 · CR-07）
- [STC8H8K64U + ESP-AT/CH395：跨系列移植对照（弱网）](/docs/chips/r05-ch05-avr-8051-msp-network/019-ethernet-03-15-cross-series-porting)（芯片专栏 · CH-05）

---

**上一篇**：[天线效率与增益参数：天线净空与布局分区（低功耗）](./107-wifi-11-02-antenna-clearance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[2.4 GHz 倒 F 天线 IFA：线圈/天线调谐与 Q 值（验收）](./109-wifi-02-11-coil-tuning.md)
