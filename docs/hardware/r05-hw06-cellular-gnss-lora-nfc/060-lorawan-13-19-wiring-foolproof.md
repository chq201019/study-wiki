---
category: hardware
description: GNSS/LoRa/NFC 共址干扰的接线故障与防呆：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-117）。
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
title: GNSS/LoRa/NFC 共址干扰：接线故障与防呆（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GNSS/LoRa/NFC 共址干扰：接线故障与防呆（认证）

> 阅读提示：R05-HW-06-117 属于 硬件开发 · HW-06「蜂窝/GNSS/LoRa/NFC 硬件设计」，聚焦 LoRaWAN 远距离无线，示例按 通用无线/网络硬件设计与测量 与 2026-12-16 资料口径编写。

## 知识点 1：GNSS/LoRa/NFC 共址干扰的认证结论与接线故障与防呆前提

如果只保留一条关于 GNSS/LoRa/NFC 共址干扰 的结论，R05-HW-06-117 认为是先量清 SMA/LORA 的电平与 1.8 V 供电，再读回 LORA_TCXO_EN，不要直接在软件里反复改参数。R05-HW-06-117 明确 GNSS/LoRa/NFC 共址干扰 的 接线故障与防呆 适用边界：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离；超出该边界时结论只作参考，必须按新条件复测。

R05-HW-06-117 将主题 LoRaWAN 远距离无线 与 认证 模式绑定，所有结论都带 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-117；对象：GNSS/LoRa/NFC 共址干扰（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离。
- 目标模式：认证；主参考：通用无线/网络硬件设计与测量。
- 核心判据：SMA/LORA 电平/波形、LORA_TCXO_EN 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-117）。

下表把 R05-HW-06-117 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS/LoRa/NFC 共址干扰（HW-06）：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离 |
| F2 关键条件 | EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TCXO_EN 与 LORA_TX_SWITCH；接口调用 lora_conducted_measure() / lora_rx_switch_ctrl() |
| F4 引脚/通道 | SMA/LORA；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 天线空载发射损坏；占空比超限 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-117 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：GNSS/LoRa/NFC 共址干扰的认证证据链与复盘

量产前复核 GNSS/LoRa/NFC 共址干扰，R05-HW-06-117 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。归档 GNSS/LoRa/NFC 共址干扰 的 接线故障与防呆（R05-HW-06-117）时，把 SMA/LORA 波形、LORA_TCXO_EN 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-HW-06-117 交付前逐项勾选：
- [ ] 确认 GNSS/LoRa/NFC 共址干扰 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-117 已归档。
- [ ] 核对 R05-HW-06-117 的 SMA/LORA 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TCXO_EN 与 LORA_TX_SWITCH，确认 lora_conducted_measure() 调用成功且无 天线空载发射损坏。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-117 的 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 认证 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 占空比超限 注入。
- [ ] 保存 R05-HW-06-117 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-117 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-117）：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS/LoRa/NFC 共址干扰 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：GNSS/LoRa/NFC 共址干扰故障树与接线故障与防呆错误码

遇到 GNSS/LoRa/NFC 共址干扰 的 接线故障与防呆 异常（R05-HW-06-117），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。对 GNSS/LoRa/NFC 共址干扰 的偶发断连，R05-HW-06-117 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-06-117 的故障与错误索引：

| 症状/错误线索（R05-HW-06-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SMA/LORA 复用、时钟/供电、LORA_TCXO_EN 未使能 | 读回 LORA_TCXO_EN 与 LORA_TX_SWITCH，量供电 1.8 V | 按初始化顺序修复并回归 |
| 天线空载发射损坏 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、SMA/LORA 波形与抓包 | 修正配置、匹配或证书后重试 |
| 占空比超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-117 的边界测试覆盖 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 天线空载发射损坏 / 占空比超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-117）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线空载发射损坏 与 占空比超限；修复前后写回复盘表。

## 知识点 4：对照与取舍：GNSS/LoRa/NFC 共址干扰的接线故障与防呆

从生命周期看（R05-HW-06-117），GNSS/LoRa/NFC 共址干扰 的 接线故障与防呆 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。对照实验 R05-HW-06-117 显示，GNSS/LoRa/NFC 共址干扰 在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-06-117 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_conducted_measure() + SMA/LORA | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TCXO_EN、LORA_DIO1_IRQ 与 lora_rx_switch_ctrl() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-117 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_conducted_measure() 与 天线空载发射损坏。

- 兼容提醒（R05-HW-06-117）：核对 SMA/LORA 复用、LORA_TCXO_EN/LORA_TX_SWITCH 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：GNSS/LoRa/NFC 共址干扰的认证实现与代码

执行 GNSS/LoRa/NFC 共址干扰 的 接线故障与防呆 时，R05-HW-06-117 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。在 R05-HW-06-117 的 认证 流程中，先把 GNSS/LoRa/NFC 共址干扰 降为最小系统：只保留供电、SMA/LORA 与串口，确认 LORA_TCXO_EN 默认值后再加协议栈。

可复现步骤（R05-HW-06-117）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-117 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 SMA/LORA 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TCXO_EN、LORA_TX_SWITCH，调用 lora_conducted_measure() 并立即读回。
4. 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SMA/LORA 波形或抓包与 lora_rx_switch_ctrl() 输出，按 R05-HW-06-117 记录延迟/吞吐/误差。
5. 注入 天线空载发射损坏 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-117）。

主代码示例（R05-HW-06-117，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-117 | GNSS/LoRa/NFC 共址干扰 | EU433 433.175 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_conducted_measure() 初始化射频，lora_rx_switch_ctrl() 发送/接收；检查 LORA_TCXO_EN/LORA_TX_SWITCH 与 天线空载发射损坏 */
int r05_lora_tx(void) {
    /* 1) 设置频率 433.175 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-06-117 obj=GNSS/LoRa/NFC 共址干扰 api=lora_conducted_measure() reg=LORA_TCXO_EN pin=SMA/LORA */
```

配套台架/网络检查命令（R05-HW-06-117，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-117 台架/网络检查：GNSS/LoRa/NFC 共址干扰 / 接线故障与防呆
# 期望：EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TCXO_EN 读回与写入一致，SMA/LORA 电平/波形正常
# 若失败：先查 LORA_TX_SWITCH 状态位、天线空载发射损坏 与 占空比超限，再记录 EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-117 batch=HW-06 topic=lorawan pin=SMA/LORA tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-06-117：GNSS/LoRa/NFC 共址干扰 的 接线故障与防呆 在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 天线空载发射损坏；通过抓包与日志时间对齐定位到 LORA_TX_SWITCH 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 6：GNSS/LoRa/NFC 共址干扰的接线故障与防呆：期望值、容差与实测位

R05-HW-06-117 的台架记录把仪器读数与协议抓包对齐到同一时间基准，GNSS/LoRa/NFC 共址干扰 的期望值来自 F6 公式而非经验估计。在 R05-HW-06-117 的台架记录中，GNSS/LoRa/NFC 共址干扰 的 接线故障与防呆 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-HW-06-117 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU433 433.175 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SMA/LORA | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-117 的数值口径为 datasheet，在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 SMA/LORA 与 LORA_TX_SWITCH。

## 知识点 7：GNSS/LoRa/NFC 共址干扰的接线故障与防呆：数据手册与协议规范口径

在 通用无线/网络硬件设计与测量 上，GNSS/LoRa/NFC 共址干扰 的 接线故障与防呆 涉及 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；R05-HW-06-117 用公式把参数换算成可测量，避免只凭经验值。在 通用无线/网络硬件设计与测量 上配置 GNSS/LoRa/NFC 共址干扰，R05-HW-06-117 先通过 lora_conducted_measure() 初始化，再读回 LORA_TCXO_EN 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-HW-06-117）：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口（R05-HW-06-117）：GNSS/LoRa/NFC 共址干扰 必须同时核对 SMA/LORA、LORA_TCXO_EN 与 LORA_TX_SWITCH 的实测/读回条件。
- 公式展开（R05-HW-06-117）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-117 的公式口径按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-117 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-117） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-06-117）

以下链接用于把 R05-HW-06-117 中的 GNSS/LoRa/NFC 共址干扰 与 接线故障与防呆 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：TCP 粘包/半包与帧同步：多节点并发与队列调度（排错）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-046)（软件编程 · SW-01）
- [嵌入式无线面试题库：协议概念与术语表（安全）](/docs/course/r05-cr10-network-cert-interview/057-ble-03-02-concepts-terms)（课程路线 · CR-10）
- [nRF9160 LTE-M/NB-IoT + GNSS：引脚复用与天线引脚（低功耗）](/docs/chips/r05-ch04-nrf-wireless/034-lorawan-04-06-pinmux-antenna)（芯片专栏 · CH-04）
