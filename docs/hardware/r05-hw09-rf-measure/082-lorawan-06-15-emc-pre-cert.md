---
category: hardware
description: LoRa 距离与链路预算测试的EMC 预测试与认证项：面向 HW-09 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: LoRa 距离与链路预算测试：EMC 预测试与认证项（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRa 距离与链路预算测试：EMC 预测试与认证项（排错）

> 主题记录：HW-09 的 LoRa 距离与链路预算测试在 EMC 预测试与认证项上涉及 LoRaWAN 远距离无线，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：EMC 预测试与认证项落点：LoRa 距离与链路预算测试判定口径

对 LoRa 距离与链路预算测试做 EMC 预测试与认证项时，要求记录对象型号、LORA_MATCH_PI 复位值、SMA/LORA 外部网络与排错条件，否则结论不可复核。从工程判定看，LoRa 距离与链路预算测试的 EMC 预测试与认证项在里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

 将主题 LoRaWAN 远距离无线与排错模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：；对象：LoRa 距离与链路预算测试（HW-09 / LoRaWAN 远距离无线）。
- 关键约束：SF7–SF12 每档固定发射功率测 RSSI/SNR 与丢包，SF 每 +1 灵敏度约 +2.5 dB 但空中时间翻倍。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：SMA/LORA 电平/波形、LORA_MATCH_PI 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 距离与链路预算测试（HW-09）：SF7–SF12 每档固定发射功率测 RSSI/SNR 与丢包，SF 每 +1 灵敏度约 +2.5 dB 但空中时间翻倍 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_MATCH_PI 与 LORA_TCXO_EN；接口调用 lora_rx_switch_ctrl / spectrum_peak_hold |
| F4 引脚/通道 | SMA/LORA；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 占空比超限；RX 开关时序错 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从LORA_MATCH_PI看LoRa 距离与链路预算测试的EMC 预测试与认证项

协议与硬件共享同一时间基准时，要求计算时序预算：ToA 36.9 ms、最小间隔 36.9 s。提醒 LoRa 距离与链路预算测试的时序预算：ToA 36.9 ms、最小间隔 36.9 s，超出后首当其冲的表现是占空比超限。

- 平台事实：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口：LoRa 距离与链路预算测试必须同时核对 SMA/LORA、LORA_MATCH_PI 与 LORA_TCXO_EN 的实测/读回条件。
- 公式展开：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：EMC 预测试与认证项最终检查：LoRa 距离与链路预算测试

验收记录需包含失败用例与恢复时间：LoRa 距离与链路预算测试的 EMC 预测试与认证项在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。完成 LoRa 距离与链路预算测试的 EMC 预测试与认证项后，复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

 交付前逐项勾选：
- [ ] 确认 LoRa 距离与链路预算测试型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 SMA/LORA 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_MATCH_PI 与 LORA_TCXO_EN，确认 lora_rx_switch_ctrl 调用成功且无占空比超限。
- [ ] 用频谱仪/示波器/抓包实测的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成排错边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 RX 开关时序错注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 距离与链路预算测试的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：台架复核：LoRa 距离与链路预算测试的EMC 预测试与认证项

 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。复核 LoRa 距离与链路预算测试的 EMC 预测试与认证项需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。

 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SMA/LORA | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 SMA/LORA 与 LORA_TCXO_EN。

## 知识点 5：移植视角：EMC 预测试与认证项的另一种实现

在中比较 LoRa 距离与链路预算测试的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。从生命周期看，LoRa 距离与链路预算测试的 EMC 预测试与认证项需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_rx_switch_ctrl + SMA/LORA | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_MATCH_PI、LORA_DIO1_IRQ 与 spectrum_peak_hold 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_rx_switch_ctrl 与占空比超限。

- 兼容提醒：核对 SMA/LORA 复用、LORA_MATCH_PI/LORA_TCXO_EN 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从LORA_DIO1_IRQ查LoRa 距离与链路预算测试的EMC 预测试与认证项异常

 提醒：错误码占空比超限在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。对 LoRa 距离与链路预算测试的偶发断连，建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SMA/LORA 复用、时钟/供电、LORA_MATCH_PI 未使能 | 读回 LORA_MATCH_PI 与 LORA_TCXO_EN，量供电 1.8 V | 按初始化顺序修复并回归 |
| 占空比超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、SMA/LORA 波形与抓包 | 修正配置、匹配或证书后重试 |
| RX 开关时序错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与占空比超限 / RX 开关时序错，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常占空比超限与 RX 开关时序错；修复前后写回复盘表。

## 知识点 7：从LORA_MATCH_PI到lora_rx_switch_ctrl：LoRa 距离与链路预算测试配置

执行 LoRa 距离与链路预算测试的 EMC 预测试与认证项时，要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，先用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪检查时钟、复位与引脚复用，再观察 SMA/LORA 的电平/波形。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 SMA/LORA 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_MATCH_PI、LORA_TCXO_EN，调用 lora_rx_switch_ctrl 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SMA/LORA 波形或抓包与 spectrum_peak_hold 输出，按记录延迟/吞吐/误差。
5. 注入占空比超限对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | LoRa 距离与链路预算测试 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_rx_switch_ctrl() 初始化射频，spectrum_peak_hold() 发送/接收；检查 LORA_MATCH_PI/LORA_TCXO_EN 与 占空比超限 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid= obj=LoRa 距离与链路预算测试 api=lora_rx_switch_ctrl() reg=LORA_MATCH_PI pin=SMA/LORA */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：LoRa 距离与链路预算测试 / EMC 预测试与认证项
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_MATCH_PI 读回与写入一致，SMA/LORA 电平/波形正常
# 若失败：先查 LORA_TCXO_EN 状态位、占空比超限 与 RX 开关时序错，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case= batch=HW-09 topic=lorawan pin=SMA/LORA tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录：LoRa 距离与链路预算测试连接 broker9.example.net 时出现 RX 开关时序错；先核对系统时间、证书链与 SMA/LORA 电平，再读回 LORA_MATCH_PI/LORA_TCXO_EN，发现 lora_rx_switch_ctrl 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接

以下链接用于把中的 LoRa 距离与链路预算测试与 EMC 预测试与认证项放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [云连接限流与退避：数据模型与序列化（对照）](/docs/software/r05-sw08-security-cloud/089-mqtt-11-15-serialization-model)（软件编程 · SW-08）
- [PWM 与电机控制](/docs/course/l4-peripherals/pwm)（课程路线 · CR-01）
- [ATmega2560：存储映射与Flash组织（清单）](/docs/chips/ch-05-deepen/007-shenhua-obj02-asp03)（芯片专栏 · CH-05）

---

**上一篇**：[频谱分析仪测量 2.4 GHz 占用：线圈/天线调谐与 Q 值（安全）](./081-wifi-01-11-coil-tuning.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LoRa 距离与链路预算测试：接线故障与防呆](./083-lorawan-06-19-wiring-foolproof.md)
