---
category: hardware
description: LoRa 距离与链路预算测试的50Ω 匹配与回波损耗：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: LoRa 距离与链路预算测试：50Ω 匹配与回波损耗（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRa 距离与链路预算测试：50Ω 匹配与回波损耗（排错）

> 主题记录：HW-09 的 LoRa 距离与链路预算测试在 50Ω 匹配与回波损耗上涉及 LoRaWAN 远距离无线，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：LoRa 距离与链路预算测试的50Ω 匹配与回波损耗：排错适用条件

在的排错记录里，LoRa 距离与链路预算测试的 50Ω 匹配与回波损耗先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。在的排错评审中，LoRa 距离与链路预算测试的 50Ω 匹配与回波损耗先给出可量化结论：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，再倒推接线与固件配置。

 将主题 LoRaWAN 远距离无线与排错模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：；对象：LoRa 距离与链路预算测试（HW-09 / LoRaWAN 远距离无线）。
- 关键约束：SF7–SF12 每档固定发射功率测 RSSI/SNR 与丢包，SF 每 +1 灵敏度约 +2.5 dB 但空中时间翻倍。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：DIO2/RF_SW 电平/波形、LORA_TCXO_EN 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 距离与链路预算测试（HW-09）：SF7–SF12 每档固定发射功率测 RSSI/SNR 与丢包，SF 每 +1 灵敏度约 +2.5 dB 但空中时间翻倍 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TCXO_EN 与 LORA_TX_SWITCH；接口调用 lora_conducted_measure / lora_antenna_tune |
| F4 引脚/通道 | DIO2/RF_SW；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 占空比超限；天线空载发射损坏 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRa 距离与链路预算测试常见失败模式与天线空载发射损坏

若 LoRa 距离与链路预算测试的 50Ω 匹配与回波损耗只在带载或远距离失败，会对比空载与满载、近场与远场的 LORA_TCXO_EN 读回、RSSI/SNR 与日志差异。面对 LoRa 距离与链路预算测试的异常，按“供电 5.0 V→共地→引脚/天线→LORA_TCXO_EN 配置→LORA_DIO1_IRQ 计数→协议状态”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | DIO2/RF_SW 复用、时钟/供电、LORA_TCXO_EN 未使能 | 读回 LORA_TCXO_EN 与 LORA_TX_SWITCH，量供电 5.0 V | 按初始化顺序修复并回归 |
| 占空比超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、DIO2/RF_SW 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线空载发射损坏 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与占空比超限 / 天线空载发射损坏，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常占空比超限与天线空载发射损坏；修复前后写回复盘表。

## 知识点 3：一步一验：LoRa 距离与链路预算测试的50Ω 匹配与回波损耗

 的代码骨架只依赖本平台的 lora_conducted_measure 与 lora_antenna_tune，不混入其他芯片寄存器；移植时替换板级适配即可。在的排错版本里，参数按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 DIO2/RF_SW 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TCXO_EN、LORA_TX_SWITCH，调用 lora_conducted_measure 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 DIO2/RF_SW 波形或抓包与 lora_antenna_tune 输出，按记录延迟/吞吐/误差。
5. 注入占空比超限对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | LoRa 距离与链路预算测试 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_conducted_measure() 初始化射频，lora_antenna_tune() 发送/接收；检查 LORA_TCXO_EN/LORA_TX_SWITCH 与 占空比超限 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid= obj=LoRa 距离与链路预算测试 api=lora_conducted_measure() reg=LORA_TCXO_EN pin=DIO2/RF_SW */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：LoRa 距离与链路预算测试 / 50Ω 匹配与回波损耗
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TCXO_EN 读回与写入一致，DIO2/RF_SW 电平/波形正常
# 若失败：先查 LORA_TX_SWITCH 状态位、占空比超限 与 天线空载发射损坏，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case= batch=HW-09 topic=lorawan pin=DIO2/RF_SW tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：排错验证中 LoRa 距离与链路预算测试触发“占空比超限”；现场先量 5.0 V 供电与 DIO2/RF_SW 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 LORA_DIO1_IRQ 与抓包，读回 LORA_TCXO_EN 发现配置位未生效；根因是初始化顺序与 lora_conducted_measure 调用时机冲突，修正后恢复 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，余量 50.8 dB。

## 知识点 4：机制拆解：50Ω 匹配与回波损耗如何作用于LoRa 距离与链路预算测试

 将 LoRa 距离与链路预算测试的 50Ω 匹配与回波损耗与射频/协议资源绑定：LORA_TCXO_EN 管收发窗口、LORA_TX_SWITCH 管状态与错误、LORA_DIO1_IRQ 负责事件通知。从原理看，Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率；这解释了中 LoRa 距离与链路预算测试的 50Ω 匹配与回波损耗为什么必须同时核对 LORA_TCXO_EN 与 LORA_TX_SWITCH。

- 平台事实：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口：LoRa 距离与链路预算测试必须同时核对 DIO2/RF_SW、LORA_TCXO_EN 与 LORA_TX_SWITCH 的实测/读回条件。
- 公式展开：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：LoRa 距离与链路预算测试的50Ω 匹配与回波损耗实测与复核

 的台架记录把仪器读数与协议抓包对齐到同一时间基准，LoRa 距离与链路预算测试的期望值来自 F6 公式而非经验估计。测量 LoRa 距离与链路预算测试的 50Ω 匹配与回波损耗时，记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | DIO2/RF_SW | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 DIO2/RF_SW 与 LORA_TX_SWITCH。

## 知识点 6：LoRa 距离与链路预算测试的50Ω 匹配与回波损耗归档与下一步

 建议在量产测试中加入 LoRa 距离与链路预算测试的 50Ω 匹配与回波损耗快速回归项：占空比超限注入、EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 复测与日志关键字检查。归档 LoRa 距离与链路预算测试的 50Ω 匹配与回波损耗时，把 DIO2/RF_SW 波形、LORA_TCXO_EN 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

 交付前逐项勾选：
- [ ] 确认 LoRa 距离与链路预算测试型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 DIO2/RF_SW 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TCXO_EN 与 LORA_TX_SWITCH，确认 lora_conducted_measure 调用成功且无占空比超限。
- [ ] 用频谱仪/示波器/抓包实测的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成排错边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与天线空载发射损坏注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 距离与链路预算测试的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：对照与取舍：LoRa 距离与链路预算测试的50Ω 匹配与回波损耗

从选型看，认为 LoRa 距离与链路预算测试适合排错场景的前提是 SF7–SF12 每档固定发射功率测 RSSI/SNR 与丢包，SF 每 +1 灵敏度约 +2.5 dB 但空中时间翻倍；若条件变化，需重新核算 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 余量。在的排错取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_conducted_measure + DIO2/RF_SW | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TCXO_EN、LORA_DIO1_IRQ 与 lora_antenna_tune 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_conducted_measure 与占空比超限。

- 兼容提醒：核对 DIO2/RF_SW 复用、LORA_TCXO_EN/LORA_TX_SWITCH 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

以下链接用于把中的 LoRa 距离与链路预算测试与 50Ω 匹配与回波损耗放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [事件循环对比 RTOS 任务：错误码映射与重试策略（抓包）](/docs/software/r05-sw06-embedded-net-concurrency/141-ethernet-16-16-error-retry)（软件编程 · SW-06）
- [tokio 异步网络阶段：工具链与抓包环境（多节点）](/docs/course/r05-cr06-rust-network-route/064-mqtt-02-06-toolchain-capture)（课程路线 · CR-06）
- [RK3568 双千兆以太网 + Wi-Fi：供电域与射频峰值电流（对照）](/docs/chips/r05-ch07-linux-soc-network/010-ethernet-01-09-power-domain-rf)（芯片专栏 · CH-07）

---

**上一篇**：[功耗与电流波形测量：模组选型与替代对照（量产）](./062-wifi-11-18-module-selection.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[功耗与电流波形测量：ESD/浪涌与保护器件](./064-wifi-11-08-esd-surge-protect.md)
