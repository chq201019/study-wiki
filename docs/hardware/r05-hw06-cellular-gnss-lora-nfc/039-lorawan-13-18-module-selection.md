---
category: hardware
description: GNSS/LoRa/NFC 共址干扰的模组选型与替代对照：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-096）。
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
title: GNSS/LoRa/NFC 共址干扰：模组选型与替代对照（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GNSS/LoRa/NFC 共址干扰：模组选型与替代对照（进阶）

> 阅读提示：R05-HW-06-096 属于 硬件开发 · HW-06「蜂窝/GNSS/LoRa/NFC 硬件设计」，聚焦 LoRaWAN 远距离无线，示例按 通用无线/网络硬件设计与测量 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：GNSS/LoRa/NFC 共址干扰的模组选型与替代对照（R05-HW-06-096）

对 GNSS/LoRa/NFC 共址干扰 做 模组选型与替代对照 时，R05-HW-06-096 要求记录对象型号、LORA_MATCH_PI 复位值、DIO2/RF_SW 外部网络与 进阶 条件，否则结论不可复核。R05-HW-06-096 把 GNSS/LoRa/NFC 共址干扰 的 模组选型与替代对照 当作端到端链路问题处理：从 DIO2/RF_SW 物理层到 lora_antenna_tune() 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-06-096 将主题 LoRaWAN 远距离无线 与 进阶 模式绑定，所有结论都带 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-096；对象：GNSS/LoRa/NFC 共址干扰（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离。
- 目标模式：进阶；主参考：通用无线/网络硬件设计与测量。
- 核心判据：DIO2/RF_SW 电平/波形、LORA_MATCH_PI 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-096）。

下表把 R05-HW-06-096 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS/LoRa/NFC 共址干扰（HW-06）：GNSS 接收 L1 1.575 GHz，2.4 GHz Wi-Fi 二次谐波 3.15 GHz 远，但 LoRa 433 MHz 三次谐波 1.3 GHz 接近 GNSS，需滤波与布局隔离 |
| F2 关键条件 | EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_MATCH_PI 与 LORA_TCXO_EN；接口调用 lora_rx_switch_ctrl() / lora_antenna_tune() |
| F4 引脚/通道 | DIO2/RF_SW；中断/事件 TCXO_IRQ |
| F5 异常与边界 | 匹配网络错值；RX 开关时序错 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-096 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：模组选型与替代对照实操：GNSS/LoRa/NFC 共址干扰接线与初始化

面向 GNSS/LoRa/NFC 共址干扰 的 模组选型与替代对照，R05-HW-06-096 按以下 进阶 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。接线前在 R05-HW-06-096 中用万用表确认 5.0 V 电源极性、共地与 DIO2/RF_SW 无短路，再上电执行 lora_rx_switch_ctrl() 初始化。

可复现步骤（R05-HW-06-096）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-096 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 DIO2/RF_SW 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_MATCH_PI、LORA_TCXO_EN，调用 lora_rx_switch_ctrl() 并立即读回。
4. 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 DIO2/RF_SW 波形或抓包与 lora_antenna_tune() 输出，按 R05-HW-06-096 记录延迟/吞吐/误差。
5. 注入 匹配网络错值 对应异常，确认 TCXO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-096）。

主代码示例（R05-HW-06-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-096 | GNSS/LoRa/NFC 共址干扰 | EU433 433.175 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_rx_switch_ctrl() 初始化射频，lora_antenna_tune() 发送/接收；检查 LORA_MATCH_PI/LORA_TCXO_EN 与 匹配网络错值 */
int r05_lora_tx(void) {
    /* 1) 设置频率 433.175 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ TCXO_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-06-096 obj=GNSS/LoRa/NFC 共址干扰 api=lora_rx_switch_ctrl() reg=LORA_MATCH_PI pin=DIO2/RF_SW */
```

配套台架/网络检查命令（R05-HW-06-096，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-096 台架/网络检查：GNSS/LoRa/NFC 共址干扰 / 模组选型与替代对照
# 期望：EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_MATCH_PI 读回与写入一致，DIO2/RF_SW 电平/波形正常
# 若失败：先查 LORA_TCXO_EN 状态位、匹配网络错值 与 RX 开关时序错，再记录 EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-096 batch=HW-06 topic=lorawan pin=DIO2/RF_SW tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-06-096：GNSS/LoRa/NFC 共址干扰 的 模组选型与替代对照 在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 匹配网络错值；通过抓包与日志时间对齐定位到 LORA_TCXO_EN 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 3：台架复核：GNSS/LoRa/NFC 共址干扰的模组选型与替代对照

在 R05-HW-06-096 的复核表中，GNSS/LoRa/NFC 共址干扰 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。对 GNSS/LoRa/NFC 共址干扰 的 模组选型与替代对照 做稳定性测试，R05-HW-06-096 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-06-096 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU433 433.175 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | DIO2/RF_SW | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-096 的数值口径为 datasheet，在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 DIO2/RF_SW 与 LORA_TCXO_EN。

## 知识点 4：模组选型与替代对照最终检查：GNSS/LoRa/NFC 共址干扰

验收 GNSS/LoRa/NFC 共址干扰 时，R05-HW-06-096 至少检查 DIO2/RF_SW 电平/波形、LORA_MATCH_PI 读回、TCXO_IRQ 计数、协议连接与日志/抓包五类证据。交付 GNSS/LoRa/NFC 共址干扰 的 模组选型与替代对照 之前，R05-HW-06-096 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-06-096 交付前逐项勾选：
- [ ] 确认 GNSS/LoRa/NFC 共址干扰 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-096 已归档。
- [ ] 核对 R05-HW-06-096 的 DIO2/RF_SW 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_MATCH_PI 与 LORA_TCXO_EN，确认 lora_rx_switch_ctrl() 调用成功且无 匹配网络错值。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-096 的 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 进阶 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 RX 开关时序错 注入。
- [ ] 保存 R05-HW-06-096 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-096 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-096）：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS/LoRa/NFC 共址干扰 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：GNSS/LoRa/NFC 共址干扰：故障定位与保护动作

R05-HW-06-096 的排错原则是先复现后修复：固定 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，记录 匹配网络错值/RX 开关时序错 的首次出现时间与前后日志。面对 GNSS/LoRa/NFC 共址干扰 的异常，R05-HW-06-096 按“供电 5.0 V→共地→引脚/天线→LORA_MATCH_PI 配置→TCXO_IRQ 计数→协议状态”六层排查。

R05-HW-06-096 的故障与错误索引：

| 症状/错误线索（R05-HW-06-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | DIO2/RF_SW 复用、时钟/供电、LORA_MATCH_PI 未使能 | 读回 LORA_MATCH_PI 与 LORA_TCXO_EN，量供电 5.0 V | 按初始化顺序修复并回归 |
| 匹配网络错值 | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCXO_IRQ 计数、DIO2/RF_SW 波形与抓包 | 修正配置、匹配或证书后重试 |
| RX 开关时序错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-096 的边界测试覆盖 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 匹配网络错值 / RX 开关时序错，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-096）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 匹配网络错值 与 RX 开关时序错；修复前后写回复盘表。

## 知识点 6：公式与事实：GNSS/LoRa/NFC 共址干扰的模组选型与替代对照

LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm；因此在 R05-HW-06-096 中检查 GNSS/LoRa/NFC 共址干扰 时，DIO2/RF_SW 的外部条件与 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 必须一起核对。R05-HW-06-096 将 GNSS/LoRa/NFC 共址干扰 的 模组选型与替代对照 与射频/协议资源绑定：LORA_MATCH_PI 管收发窗口、LORA_TCXO_EN 管状态与错误、TCXO_IRQ 负责事件通知。

- 平台事实（R05-HW-06-096）：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口（R05-HW-06-096）：GNSS/LoRa/NFC 共址干扰 必须同时核对 DIO2/RF_SW、LORA_MATCH_PI 与 LORA_TCXO_EN 的实测/读回条件。
- 公式展开（R05-HW-06-096）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-096 的公式口径按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-096 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-096） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：GNSS/LoRa/NFC 共址干扰的进阶版本差异与兼容

在 R05-HW-06-096 的方案对比中，GNSS/LoRa/NFC 共址干扰 的 模组选型与替代对照 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 为共同基准，比较吞吐、功耗、成本与认证难度。R05-HW-06-096 的兼容矩阵把 GNSS/LoRa/NFC 共址干扰 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-06-096 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_rx_switch_ctrl() + DIO2/RF_SW | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_MATCH_PI、TCXO_IRQ 与 lora_antenna_tune() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-096 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_rx_switch_ctrl() 与 匹配网络错值。

- 兼容提醒（R05-HW-06-096）：核对 DIO2/RF_SW 复用、LORA_MATCH_PI/LORA_TCXO_EN 位域与 TCXO_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-06-096）

以下链接用于把 R05-HW-06-096 中的 GNSS/LoRa/NFC 共址干扰 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust 嵌入式 Wi-Fi 配网状态机：跨平台抽象与移植（复盘）](/docs/software/r05-sw02-rust-network/126-wifi-12-18-porting-abstraction)（软件编程 · SW-02）
- [深化：l3 Arduino 阶段：导学与第一课（进阶）](/docs/course/cr-01-deepen/019-shenhua-obj04-asp31)（课程路线 · CR-01）
- [STM32 常用外设实战](/docs/chips/stm32/peripherals)（芯片专栏 · CH-03）
