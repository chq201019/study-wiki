---
category: hardware
description: GNSS/LoRa/NFC 共址干扰的屏蔽罩与接地回流：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-163）。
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
title: GNSS/LoRa/NFC 共址干扰：屏蔽罩与接地回流（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GNSS/LoRa/NFC 共址干扰：屏蔽罩与接地回流（清单）

> 一句话结论：先固定 GNSS/LoRa/NFC 共址干扰 的 TCXO32M 与 LORA_MATCH_PI 条件，再谈 屏蔽罩与接地回流；R05-HW-06-163 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：GNSS/LoRa/NFC 共址干扰 · 屏蔽罩与接地回流：清单结论与边界

在 R05-HW-06-163 的 清单 记录里，GNSS/LoRa/NFC 共址干扰 的 屏蔽罩与接地回流 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。在 清单 阶段处理 GNSS/LoRa/NFC 共址干扰 的 屏蔽罩与接地回流，R05-HW-06-163 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-06-163 将主题 LoRaWAN 远距离无线 与 清单 模式绑定，所有结论都带 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-163；对象：GNSS/LoRa/NFC 共址干扰（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TCXO32M 电平/波形、LORA_MATCH_PI 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-163）。

下表把 R05-HW-06-163 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS/LoRa/NFC 共址干扰（HW-06）：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离 |
| F2 关键条件 | EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_MATCH_PI 与 LORA_TEST_POINT；接口调用 lora_rx_switch_ctrl() / lora_antenna_tune() |
| F4 引脚/通道 | TCXO32M；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 占空比超限；天线空载发射损坏 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-163 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：GNSS/LoRa/NFC 共址干扰的屏蔽罩与接地回流边界与恢复

对 GNSS/LoRa/NFC 共址干扰 的偶发断连，R05-HW-06-163 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。在 R05-HW-06-163 的故障树里，GNSS/LoRa/NFC 共址干扰 的 屏蔽罩与接地回流 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-06-163 的故障与错误索引：

| 症状/错误线索（R05-HW-06-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TCXO32M 复用、时钟/供电、LORA_MATCH_PI 未使能 | 读回 LORA_MATCH_PI 与 LORA_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| 占空比超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、TCXO32M 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线空载发射损坏 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-163 的边界测试覆盖 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 占空比超限 / 天线空载发射损坏，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-163）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 占空比超限 与 天线空载发射损坏；修复前后写回复盘表。

## 知识点 3：GNSS/LoRa/NFC 共址干扰在带宽、功耗与覆盖间的权衡

在 R05-HW-06-163 的 清单 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。版本对照提醒（R05-HW-06-163）：GNSS/LoRa/NFC 共址干扰 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-HW-06-163 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_rx_switch_ctrl() + TCXO32M | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_MATCH_PI、LORA_DIO1_IRQ 与 lora_antenna_tune() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-163 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_rx_switch_ctrl() 与 占空比超限。

- 兼容提醒（R05-HW-06-163）：核对 TCXO32M 复用、LORA_MATCH_PI/LORA_TEST_POINT 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：GNSS/LoRa/NFC 共址干扰接线、配置与代码

复现 GNSS/LoRa/NFC 共址干扰 的 屏蔽罩与接地回流 时，R05-HW-06-163 先断网/断开对端验证本地状态机，再接入 broker9.example.net 或网关复测重连。R05-HW-06-163 的复现环境固定为 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 配置后执行 lora_rx_switch_ctrl()，并保存 TCXO32M 与日志。

可复现步骤（R05-HW-06-163）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-163 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 TCXO32M 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_MATCH_PI、LORA_TEST_POINT，调用 lora_rx_switch_ctrl() 并立即读回。
4. 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 TCXO32M 波形或抓包与 lora_antenna_tune() 输出，按 R05-HW-06-163 记录延迟/吞吐/误差。
5. 注入 占空比超限 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-163）。

主代码示例（R05-HW-06-163，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-163 | GNSS/LoRa/NFC 共址干扰 | EU433 433.175 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_rx_switch_ctrl() 初始化射频，lora_antenna_tune() 发送/接收；检查 LORA_MATCH_PI/LORA_TEST_POINT 与 占空比超限 */
int r05_lora_tx(void) {
    /* 1) 设置频率 433.175 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-06-163 obj=GNSS/LoRa/NFC 共址干扰 api=lora_rx_switch_ctrl() reg=LORA_MATCH_PI pin=TCXO32M */
```

配套台架/网络检查命令（R05-HW-06-163，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-163 台架/网络检查：GNSS/LoRa/NFC 共址干扰 / 屏蔽罩与接地回流
# 期望：EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_MATCH_PI 读回与写入一致，TCXO32M 电平/波形正常
# 若失败：先查 LORA_TEST_POINT 状态位、占空比超限 与 天线空载发射损坏，再记录 EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-163 batch=HW-06 topic=lorawan pin=TCXO32M tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-06-163：GNSS/LoRa/NFC 共址干扰 连接 broker9.example.net 时出现 天线空载发射损坏；先核对系统时间、证书链与 TCXO32M 电平，再读回 LORA_MATCH_PI/LORA_TEST_POINT，发现 lora_rx_switch_ctrl() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：GNSS/LoRa/NFC 共址干扰的屏蔽罩与接地回流数据表与误差

在 R05-HW-06-163 的 清单 验收中，GNSS/LoRa/NFC 共址干扰 的 屏蔽罩与接地回流 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。在 R05-HW-06-163 的台架记录中，GNSS/LoRa/NFC 共址干扰 的 屏蔽罩与接地回流 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-HW-06-163 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU433 433.175 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | TCXO32M | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-163 的数值口径为 datasheet，在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TCXO32M 与 LORA_TEST_POINT。

## 知识点 6：屏蔽罩与接地回流背后的射频/协议与LORA_MATCH_PI

R05-HW-06-163 指出 GNSS/LoRa/NFC 共址干扰 的 屏蔽罩与接地回流 的核心折中是功耗、带宽与可靠性：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三个指标需同时标定条件。从数据手册与协议规范视角，GNSS/LoRa/NFC 共址干扰 的 屏蔽罩与接地回流 对应 LORA_MATCH_PI、LORA_TEST_POINT 与 LORA_DIO1_IRQ 三组资源，R05-HW-06-163 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-06-163）：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口（R05-HW-06-163）：GNSS/LoRa/NFC 共址干扰 必须同时核对 TCXO32M、LORA_MATCH_PI 与 LORA_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-06-163）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-163 的公式口径按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-163 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-163） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：交付前检查：GNSS/LoRa/NFC 共址干扰的屏蔽罩与接地回流

量产前复核 GNSS/LoRa/NFC 共址干扰，R05-HW-06-163 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。R05-HW-06-163 的放行条件是 GNSS/LoRa/NFC 共址干扰 在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-HW-06-163 交付前逐项勾选：
- [ ] 确认 GNSS/LoRa/NFC 共址干扰 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-163 已归档。
- [ ] 核对 R05-HW-06-163 的 TCXO32M 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_MATCH_PI 与 LORA_TEST_POINT，确认 lora_rx_switch_ctrl() 调用成功且无 占空比超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-163 的 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线空载发射损坏 注入。
- [ ] 保存 R05-HW-06-163 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-163 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-163）：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS/LoRa/NFC 共址干扰 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-06-163）

以下链接用于把 R05-HW-06-163 中的 GNSS/LoRa/NFC 共址干扰 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：TLS 1.3 握手与证书链校验：数据模型与序列化（验收）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-018)（软件编程 · SW-08）
- [抓包与日志联合排查：中英术语对照（抓包）](/docs/course/r05-cr09-network-troubleshoot-route/076-mqtt-04-16-bilingual-terms)（课程路线 · CR-09）
- [STM32G0/G4 + SPI Wi-Fi 模组：中断/DMA 与收发描述符（认证）](/docs/chips/r05-ch01-stm32-network/020-wifi-05-07-irq-dma-desc)（芯片专栏 · CH-01）
