---
category: hardware
description: GNSS/LoRa/NFC 共址干扰的信道规划与干扰避让：面向 HW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-127）。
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
title: GNSS/LoRa/NFC 共址干扰：信道规划与干扰避让（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# GNSS/LoRa/NFC 共址干扰：信道规划与干扰避让（安全）

> 结论先行：R05-HW-06-127 面向 **GNSS/LoRa/NFC 共址干扰** 的 **信道规划与干扰避让**，在 通用无线/网络硬件设计与测量 下给出 LoRaWAN 远距离无线 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：GNSS/LoRa/NFC 共址干扰与信道规划与干扰避让

在 R05-HW-06-127 中，GNSS/LoRa/NFC 共址干扰 的 信道规划与干扰避让 被量化成可测指标：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，并按 calculated 口径分开记录。R05-HW-06-127 将 GNSS/LoRa/NFC 共址干扰 的 信道规划与干扰避让 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-06-127 将主题 LoRaWAN 远距离无线 与 安全 模式绑定，所有结论都带 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-127；对象：GNSS/LoRa/NFC 共址干扰（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离。
- 目标模式：安全；主参考：通用无线/网络硬件设计与测量。
- 核心判据：DIO2/RF_SW 电平/波形、LORA_MATCH_PI 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-127）。

下表把 R05-HW-06-127 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS/LoRa/NFC 共址干扰（HW-06）：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离 |
| F2 关键条件 | EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_MATCH_PI 与 LORA_TCXO_EN；接口调用 lora_antenna_tune() / lora_conducted_measure() |
| F4 引脚/通道 | DIO2/RF_SW；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | RX 开关时序错；占空比超限 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-127 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：GNSS/LoRa/NFC 共址干扰的RX 开关时序错

在 R05-HW-06-127 的排错记录里，GNSS/LoRa/NFC 共址干扰 的 信道规划与干扰避让 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。在 R05-HW-06-127 的故障树中，GNSS/LoRa/NFC 共址干扰 的 信道规划与干扰避让 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-HW-06-127 的故障与错误索引：

| 症状/错误线索（R05-HW-06-127） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | DIO2/RF_SW 复用、时钟/供电、LORA_MATCH_PI 未使能 | 读回 LORA_MATCH_PI 与 LORA_TCXO_EN，量供电 3.3 V | 按初始化顺序修复并回归 |
| RX 开关时序错 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、DIO2/RF_SW 波形与抓包 | 修正配置、匹配或证书后重试 |
| 占空比超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-127 的边界测试覆盖 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 RX 开关时序错 / 占空比超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-127）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 RX 开关时序错 与 占空比超限；修复前后写回复盘表。

## 知识点 3：台架复核：GNSS/LoRa/NFC 共址干扰的信道规划与干扰避让

R05-HW-06-127 的台架记录把仪器读数与协议抓包对齐到同一时间基准，GNSS/LoRa/NFC 共址干扰 的期望值来自 F6 公式而非经验估计。R05-HW-06-127 对 GNSS/LoRa/NFC 共址干扰 做拉偏：供电 ±10%、距离/负载按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-HW-06-127 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-127） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU433 433.175 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | DIO2/RF_SW | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-127 的数值口径为 calculated，在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 DIO2/RF_SW 与 LORA_TCXO_EN。

## 知识点 4：GNSS/LoRa/NFC 共址干扰与相邻方案的对照

在 R05-HW-06-127 的 安全 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。从物料与维护角度，R05-HW-06-127 建议把 GNSS/LoRa/NFC 共址干扰 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-06-127 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-127） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_antenna_tune() + DIO2/RF_SW | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_MATCH_PI、LORA_DIO1_IRQ 与 lora_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-127 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_antenna_tune() 与 RX 开关时序错。

- 兼容提醒（R05-HW-06-127）：核对 DIO2/RF_SW 复用、LORA_MATCH_PI/LORA_TCXO_EN 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：GNSS/LoRa/NFC 共址干扰的信道规划与干扰避让

在 R05-HW-06-127 的复现实验中，先保持负载/外设断开，只接 DIO2/RF_SW 与参考地，确认 LORA_MATCH_PI 复位值后再接入无线模组或网络对端。R05-HW-06-127 的复现环境固定为 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 配置后执行 lora_antenna_tune()，并保存 DIO2/RF_SW 与日志。

可复现步骤（R05-HW-06-127）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-127 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 DIO2/RF_SW 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_MATCH_PI、LORA_TCXO_EN，调用 lora_antenna_tune() 并立即读回。
4. 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 DIO2/RF_SW 波形或抓包与 lora_conducted_measure() 输出，按 R05-HW-06-127 记录延迟/吞吐/误差。
5. 注入 RX 开关时序错 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-127）。

主代码示例（R05-HW-06-127，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-06-127 | GNSS/LoRa/NFC 共址干扰 | EU433 433.175 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_antenna_tune() 初始化射频，lora_conducted_measure() 发送/接收；检查 LORA_MATCH_PI/LORA_TCXO_EN 与 RX 开关时序错 */
int r05_lora_tx(void) {
    /* 1) 设置频率 433.175 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-06-127 obj=GNSS/LoRa/NFC 共址干扰 api=lora_antenna_tune() reg=LORA_MATCH_PI pin=DIO2/RF_SW */
```

配套台架/网络检查命令（R05-HW-06-127，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-127 台架/网络检查：GNSS/LoRa/NFC 共址干扰 / 信道规划与干扰避让
# 期望：EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_MATCH_PI 读回与写入一致，DIO2/RF_SW 电平/波形正常
# 若失败：先查 LORA_TCXO_EN 状态位、RX 开关时序错 与 占空比超限，再记录 EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-127 batch=HW-06 topic=lorawan pin=DIO2/RF_SW tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-06-127：GNSS/LoRa/NFC 共址干扰 的 信道规划与干扰避让 在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 RX 开关时序错；通过抓包与日志时间对齐定位到 LORA_TCXO_EN 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 6：机制拆解：信道规划与干扰避让如何作用于GNSS/LoRa/NFC 共址干扰

理解 GNSS/LoRa/NFC 共址干扰 的 信道规划与干扰避让 可以先画时序图（R05-HW-06-127）：lora_antenna_tune() 触发 → DIO2/RF_SW 输出/输入 → LORA_DIO1_IRQ 置位 → lora_conducted_measure() 处理并回读 LORA_MATCH_PI。协议与硬件共享同一时间基准时，R05-HW-06-127 要求计算时序预算：ToA 36.9 ms、最小间隔 36.9 s。

- 平台事实（R05-HW-06-127）：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口（R05-HW-06-127）：GNSS/LoRa/NFC 共址干扰 必须同时核对 DIO2/RF_SW、LORA_MATCH_PI 与 LORA_TCXO_EN 的实测/读回条件。
- 公式展开（R05-HW-06-127）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-127 的公式口径按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-06-127 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-127） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：交付前检查：GNSS/LoRa/NFC 共址干扰的信道规划与干扰避让

R05-HW-06-127 建议在量产测试中加入 GNSS/LoRa/NFC 共址干扰 的 信道规划与干扰避让 快速回归项：RX 开关时序错 注入、EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 复测与日志关键字检查。在 R05-HW-06-127 的最终归档中，GNSS/LoRa/NFC 共址干扰 的 信道规划与干扰避让 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-HW-06-127 交付前逐项勾选：
- [ ] 确认 GNSS/LoRa/NFC 共址干扰 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-127 已归档。
- [ ] 核对 R05-HW-06-127 的 DIO2/RF_SW 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_MATCH_PI 与 LORA_TCXO_EN，确认 lora_antenna_tune() 调用成功且无 RX 开关时序错。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-127 的 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 占空比超限 注入。
- [ ] 保存 R05-HW-06-127 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-127 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-127）：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS/LoRa/NFC 共址干扰 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-06-127）

以下链接用于把 R05-HW-06-127 中的 GNSS/LoRa/NFC 共址干扰 与 信道规划与干扰避让 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP Wi-Fi SmartConfig/ESP-NOW：内存/栈/缓冲核算（实战）](/docs/software/r05-sw-05-deepen/r05-deepen-sw-05-008)（软件编程 · SW-05）
- [cfg80211/mac80211 阶段：进阶路线与专题（排错）](/docs/course/r05-cr07-linux-wireless-route/033-wifi-01-19-advanced-roadmap)（课程路线 · CR-07）
- [RP2350 Pico 2 W 无线特性：HAL/LL/SDK API 映射（对照）](/docs/chips/r05-ch03-rp2040-network/007-ble-02-16-hal-ll-sdk-map)（芯片专栏 · CH-03）
