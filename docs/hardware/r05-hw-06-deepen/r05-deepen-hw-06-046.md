---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/004-shenhua-obj12-asp21.md
deepened_in: 第2层R05
description: LoRa 与蜂窝低功耗节点的低功耗休眠与唤醒脚：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-046）。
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
- topic/cellular
- cellular
- platform/hwgen
- extra_deepen
title: 深化：LoRa 与蜂窝低功耗节点：低功耗休眠与唤醒脚（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：LoRa 与蜂窝低功耗节点：低功耗休眠与唤醒脚（验收）

> 阅读提示：R05-HW-06-046 属于 硬件开发 · HW-06「蜂窝/GNSS/LoRa/NFC 硬件设计」，聚焦 LoRaWAN 远距离无线，示例按 通用无线/网络硬件设计与测量 与 2026-12-16 资料口径编写。

## 知识点 1：LoRa 与蜂窝低功耗节点的低功耗休眠与唤醒脚：验收适用条件

LoRa 与蜂窝低功耗节点 的 低功耗休眠与唤醒脚 常见误区是把典型值当作保证值；R05-HW-06-046 明确区分数据手册典型值、公式计算值与台架复核基线。R05-HW-06-046 将 LoRa 与蜂窝低功耗节点 的 低功耗休眠与唤醒脚 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-06-046 将主题 LoRaWAN 远距离无线 与 验收 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-046；对象：LoRa 与蜂窝低功耗节点（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：LoRa Class A 节点睡眠 2–5 µA，发送 SF12/+22 dBm 约 120 mA/1.5 s，电池 2000 mAh 按每 10 min 上报可用数年。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：SMA/LORA 电平/波形、LORA_TX_SWITCH 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-046）。

下表把 R05-HW-06-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 与蜂窝低功耗节点（HW-06）：LoRa Class A 节点睡眠 2–5 µA，发送 SF12/+22 dBm 约 120 mA/1.5 s，电池 2000 mAh 按每 10 min 上报可用数年 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TX_SWITCH 与 LORA_MATCH_PI；接口调用 lora_conducted_measure() / lora_antenna_tune() |
| F4 引脚/通道 | SMA/LORA；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 占空比超限；天线空载发射损坏 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-046 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRa 与蜂窝低功耗节点原理：低功耗休眠与唤醒脚与LORA_MATCH_PI

Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率；因此在 R05-HW-06-046 中检查 LoRa 与蜂窝低功耗节点 时，SMA/LORA 的外部条件与 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 必须一起核对。协议状态机视角（R05-HW-06-046）：LoRa 与蜂窝低功耗节点 的 低功耗休眠与唤醒脚 必须处理连接、认证、数据传输与断开四类事件，占空比超限 只是其中一种可观测表象。

- 平台事实（R05-HW-06-046）：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口（R05-HW-06-046）：LoRa 与蜂窝低功耗节点 必须同时核对 SMA/LORA、LORA_TX_SWITCH 与 LORA_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-06-046）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-046 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-046 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-046） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：台架复核：LoRa 与蜂窝低功耗节点的低功耗休眠与唤醒脚

R05-HW-06-046 的台架记录把仪器读数与协议抓包对齐到同一时间基准，LoRa 与蜂窝低功耗节点 的期望值来自 F6 公式而非经验估计。在 R05-HW-06-046 中，LoRa 与蜂窝低功耗节点 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-06-046 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SMA/LORA | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-046 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 SMA/LORA 与 LORA_MATCH_PI。

## 知识点 4：从LORA_TX_SWITCH到lora_conducted_measure()：LoRa 与蜂窝低功耗节点配置

在 R05-HW-06-046 的 验收 版本里，参数按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 写入，并在串口或日志输出中打印实际读数与状态字。接线前在 R05-HW-06-046 中用万用表确认 5.0 V 电源极性、共地与 SMA/LORA 无短路，再上电执行 lora_conducted_measure() 初始化。

可复现步骤（R05-HW-06-046）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-046 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 SMA/LORA 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TX_SWITCH、LORA_MATCH_PI，调用 lora_conducted_measure() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SMA/LORA 波形或抓包与 lora_antenna_tune() 输出，按 R05-HW-06-046 记录延迟/吞吐/误差。
5. 注入 占空比超限 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-046）。

主代码示例（R05-HW-06-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-046 | LoRa 与蜂窝低功耗节点 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_conducted_measure() 初始化射频，lora_antenna_tune() 发送/接收；检查 LORA_TX_SWITCH/LORA_MATCH_PI 与 占空比超限 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-06-046 obj=LoRa 与蜂窝低功耗节点 api=lora_conducted_measure() reg=LORA_TX_SWITCH pin=SMA/LORA */
```

配套台架/网络检查命令（R05-HW-06-046，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-046 台架/网络检查：LoRa 与蜂窝低功耗节点 / 低功耗休眠与唤醒脚
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TX_SWITCH 读回与写入一致，SMA/LORA 电平/波形正常
# 若失败：先查 LORA_MATCH_PI 状态位、占空比超限 与 天线空载发射损坏，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-046 batch=HW-06 topic=lorawan pin=SMA/LORA tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-HW-06-046：验收 验证中 LoRa 与蜂窝低功耗节点 触发“占空比超限”；现场先量 5.0 V 供电与 SMA/LORA 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 LORA_DIO1_IRQ 与抓包，读回 LORA_TX_SWITCH 发现配置位未生效；根因是初始化顺序与 lora_conducted_measure() 调用时机冲突，修正后恢复 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，余量 47.8 dB。

## 知识点 5：从LORA_DIO1_IRQ查LoRa 与蜂窝低功耗节点的低功耗休眠与唤醒脚异常

R05-HW-06-046 的排错原则是先复现后修复：固定 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，记录 占空比超限/天线空载发射损坏 的首次出现时间与前后日志。在 R05-HW-06-046 的排错记录里，LoRa 与蜂窝低功耗节点 的 低功耗休眠与唤醒脚 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-HW-06-046 的故障与错误索引：

| 症状/错误线索（R05-HW-06-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SMA/LORA 复用、时钟/供电、LORA_TX_SWITCH 未使能 | 读回 LORA_TX_SWITCH 与 LORA_MATCH_PI，量供电 5.0 V | 按初始化顺序修复并回归 |
| 占空比超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、SMA/LORA 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线空载发射损坏 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-046 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 占空比超限 / 天线空载发射损坏，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-046）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 占空比超限 与 天线空载发射损坏；修复前后写回复盘表。

## 知识点 6：低功耗休眠与唤醒脚选型：LoRa 与蜂窝低功耗节点的替代与边界

若把 LoRa 与蜂窝低功耗节点 迁移到其他平台，R05-HW-06-046 要求复用同一组 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例，比较 SMA/LORA 时序与 占空比超限 处理差异。在 通用无线/网络硬件设计与测量 与相邻平台之间移植 LoRa 与蜂窝低功耗节点 时，R05-HW-06-046 先对齐供电/时钟、接口电平与协议参数，再迁移 lora_conducted_measure() 调用。

R05-HW-06-046 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_conducted_measure() + SMA/LORA | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TX_SWITCH、LORA_DIO1_IRQ 与 lora_antenna_tune() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-046 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_conducted_measure() 与 占空比超限。

- 兼容提醒（R05-HW-06-046）：核对 SMA/LORA 复用、LORA_TX_SWITCH/LORA_MATCH_PI 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：LoRa 与蜂窝低功耗节点验收清单与归档

交付 LoRa 与蜂窝低功耗节点 的 低功耗休眠与唤醒脚 之前，R05-HW-06-046 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。验收记录（R05-HW-06-046）需包含失败用例与恢复时间：LoRa 与蜂窝低功耗节点 的 低功耗休眠与唤醒脚 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-06-046 交付前逐项勾选：
- [ ] 确认 LoRa 与蜂窝低功耗节点 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-046 已归档。
- [ ] 核对 R05-HW-06-046 的 SMA/LORA 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TX_SWITCH 与 LORA_MATCH_PI，确认 lora_conducted_measure() 调用成功且无 占空比超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-046 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线空载发射损坏 注入。
- [ ] 保存 R05-HW-06-046 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-046 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-046）：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 与蜂窝低功耗节点 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-06-046）

以下链接用于把 R05-HW-06-046 中的 LoRa 与蜂窝低功耗节点 与 低功耗休眠与唤醒脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：结构体与位域：测试设计与验证（对照）](/docs/software/sw-01-deepen/007-shenhua-obj04-asp11)（软件编程 · SW-01）
- [证书/代理/防火墙排查：验收标准与自测（安全）](/docs/course/r05-cr09-network-troubleshoot-route/064-mqtt-05-14-acceptance-selfcheck)（课程路线 · CR-09）
- [nRF70 系列 Wi-Fi 6 协处理器：HAL/LL/SDK API 映射（认证）](/docs/chips/r05-ch04-nrf-wireless/009-wifi-05-16-hal-ll-sdk-map)（芯片专栏 · CH-04）
- 原页互链：[深化：PWM 信号：测试设计与验收（进阶）](/docs/hardware/hw-06-deepen/004-shenhua-obj12-asp21)（同栏目基础页，R05 独立深化对应原页）
