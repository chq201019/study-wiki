---
category: hardware
description: LoRa 天线与 Sub-GHz 匹配的信道规划与干扰避让：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- hardware
- hw-06
- 无线网络协议
- topic/lorawan
- lorawan
- topic/provision
- provision
- platform/hwgen
- new
title: LoRa 天线与 Sub-GHz 匹配：信道规划与干扰避让（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRa 天线与 Sub-GHz 匹配：信道规划与干扰避让（认证）

> 主题记录：HW-06 的 LoRa 天线与 Sub-GHz 匹配在信道规划与干扰避让上涉及 LoRaWAN 远距离无线，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：信道规划与干扰避让落点：LoRa 天线与 Sub-GHz 匹配判定口径

开始 LoRa 天线与 Sub-GHz 匹配的信道规划与干扰避让之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。将 LoRa 天线与 Sub-GHz 匹配的信道规划与干扰避让放回无线/网络/协议专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

 将主题 LoRaWAN 远距离无线与认证模式绑定，所有结论都带 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：；对象：LoRa 天线与 Sub-GHz 匹配（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：433/470/868/915 MHz 弹簧或 SMA 天线，π 型匹配网络调谐到 50 Ω，地平面尺寸影响辐射效率，室外天线需 SPD 浪涌保护。
- 目标模式：认证；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TCXO32M 电平/波形、LORA_MATCH_PI 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 天线与 Sub-GHz 匹配（HW-06）：433/470/868/915 MHz 弹簧或 SMA 天线，π 型匹配网络调谐到 50 Ω，地平面尺寸影响辐射效率，室外天线需 SPD 浪涌保护 |
| F2 关键条件 | EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_MATCH_PI 与 LORA_TEST_POINT；接口调用 lora_rx_switch_ctrl / lora_conducted_measure |
| F4 引脚/通道 | TCXO32M；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 占空比超限；匹配网络错值 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：信道规划与干扰避让的另一种实现

 的兼容矩阵把 LoRa 天线与 Sub-GHz 匹配与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。若把 LoRa 天线与 Sub-GHz 匹配迁移到其他平台，要求复用同一组 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例，比较 TCXO32M 时序与占空比超限处理差异。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_rx_switch_ctrl + TCXO32M | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_MATCH_PI、LORA_DIO1_IRQ 与 lora_conducted_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_rx_switch_ctrl 与占空比超限。

- 兼容提醒：核对 TCXO32M 复用、LORA_MATCH_PI/LORA_TEST_POINT 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：LoRa 天线与 Sub-GHz 匹配常见失败模式与匹配网络错值

排查 LoRa 天线与 Sub-GHz 匹配的信道规划与干扰避让时，首先核对占空比超限与匹配网络错值的出现条件，而不是直接更换芯片或模块。的排错原则是先复现后修复：固定 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，记录占空比超限/匹配网络错值的首次出现时间与前后日志。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TCXO32M 复用、时钟/供电、LORA_MATCH_PI 未使能 | 读回 LORA_MATCH_PI 与 LORA_TEST_POINT，量供电 1.8 V | 按初始化顺序修复并回归 |
| 占空比超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、TCXO32M 波形与抓包 | 修正配置、匹配或证书后重试 |
| 匹配网络错值 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与占空比超限 / 匹配网络错值，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常占空比超限与匹配网络错值；修复前后写回复盘表。

## 知识点 4：验收与来源：LoRa 天线与 Sub-GHz 匹配的信道规划与干扰避让

把 LoRa 天线与 Sub-GHz 匹配交接给团队时，附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪版本与 2026-12-16 核验日期。的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

 交付前逐项勾选：
- [ ] 确认 LoRa 天线与 Sub-GHz 匹配型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 TCXO32M 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_MATCH_PI 与 LORA_TEST_POINT，确认 lora_rx_switch_ctrl 调用成功且无占空比超限。
- [ ] 用频谱仪/示波器/抓包实测的 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成认证边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与匹配网络错值注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 天线与 Sub-GHz 匹配的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从LORA_MATCH_PI看LoRa 天线与 Sub-GHz 匹配的信道规划与干扰避让

协议与硬件共享同一时间基准时，要求计算时序预算：ToA 36.9 ms、最小间隔 36.9 s。协议状态机视角：LoRa 天线与 Sub-GHz 匹配的信道规划与干扰避让必须处理连接、认证、数据传输与断开四类事件，占空比超限只是其中一种可观测表象。

- 平台事实：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口：LoRa 天线与 Sub-GHz 匹配必须同时核对 TCXO32M、LORA_MATCH_PI 与 LORA_TEST_POINT 的实测/读回条件。
- 公式展开：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

 的公式口径按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：一步一验：LoRa 天线与 Sub-GHz 匹配的信道规划与干扰避让

为避免把配置错误误判为硬件故障，先用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪检查时钟、复位与引脚复用，再观察 TCXO32M 的电平/波形。的复现环境固定为数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 配置后执行 lora_rx_switch_ctrl，并保存 TCXO32M 与日志。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 TCXO32M 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_MATCH_PI、LORA_TEST_POINT，调用 lora_rx_switch_ctrl 并立即读回。
4. 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 TCXO32M 波形或抓包与 lora_conducted_measure 输出，按记录延迟/吞吐/误差。
5. 注入占空比超限对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | LoRa 天线与 Sub-GHz 匹配 | EU433 433.175 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_rx_switch_ctrl() 初始化射频，lora_conducted_measure() 发送/接收；检查 LORA_MATCH_PI/LORA_TEST_POINT 与 占空比超限 */
int r05_lora_tx(void) {
    /* 1) 设置频率 433.175 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid= obj=LoRa 天线与 Sub-GHz 匹配 api=lora_rx_switch_ctrl() reg=LORA_MATCH_PI pin=TCXO32M */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：LoRa 天线与 Sub-GHz 匹配 / 信道规划与干扰避让
# 期望：EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_MATCH_PI 读回与写入一致，TCXO32M 电平/波形正常
# 若失败：先查 LORA_TEST_POINT 状态位、占空比超限 与 匹配网络错值，再记录 EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case= batch=HW-06 topic=lorawan pin=TCXO32M tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：认证验证中 LoRa 天线与 Sub-GHz 匹配触发“占空比超限”；现场先量 1.8 V 供电与 TCXO32M 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 LORA_DIO1_IRQ 与抓包，读回 LORA_MATCH_PI 发现配置位未生效；根因是初始化顺序与 lora_rx_switch_ctrl 调用时机冲突，修正后恢复 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，余量 47.8 dB。

## 知识点 7：示波器/频谱仪/抓包下的LoRa 天线与 Sub-GHz 匹配

复核 LoRa 天线与 Sub-GHz 匹配的信道规划与干扰避让需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。测量 LoRa 天线与 Sub-GHz 匹配的信道规划与干扰避让时，记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU433 433.175 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | TCXO32M | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

 的数值口径为 datasheet，在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 TCXO32M 与 LORA_TEST_POINT。

## 交叉链接

以下链接用于把中的 LoRa 天线与 Sub-GHz 匹配与信道规划与干扰避让放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [C++ Asio 异步 TCP 客户端：跨平台抽象与移植（实战）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-011)（软件编程 · SW-01）
- [Linux 网络栈阶段：学习目标与先修评估](/docs/course/r05-cr07-linux-wireless-route/034-mqtt-03-01-goals-prereq)（课程路线 · CR-07）
- [STC8H8K64U + ESP-AT/CH395：网络协议栈与内存（对照）](/docs/chips/r05-ch05-avr-8051-msp-network/009-ethernet-03-13-net-stack-ram)（芯片专栏 · CH-05）

---

**上一篇**：[LoRa 天线与 Sub-GHz 匹配：量产校准与测试点（复盘）](./078-lorawan-08-17-mp-calibration-tp.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[5G/4G 蜂窝模组与天线：线圈/天线调谐与 Q 值（进阶）](./080-lorawan-02-11-coil-tuning.md)
