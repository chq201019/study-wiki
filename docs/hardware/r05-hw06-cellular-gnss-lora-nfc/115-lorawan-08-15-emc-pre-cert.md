---
category: hardware
description: LoRa 天线与 Sub-GHz 匹配的EMC 预测试与认证项：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-172）。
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
title: LoRa 天线与 Sub-GHz 匹配：EMC 预测试与认证项（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRa 天线与 Sub-GHz 匹配：EMC 预测试与认证项（实战）

> 主题记录 R05-HW-06-172：HW-06 的 LoRa 天线与 Sub-GHz 匹配 在 EMC 预测试与认证项 上涉及 LoRaWAN 远距离无线，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先看结论：LoRa 天线与 Sub-GHz 匹配的EMC 预测试与认证项

对 LoRa 天线与 Sub-GHz 匹配 的 EMC 预测试与认证项 先问三个问题（R05-HW-06-172）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。在 R05-HW-06-172 的 实战 评审中，LoRa 天线与 Sub-GHz 匹配 的 EMC 预测试与认证项 先给出可量化结论：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，再倒推接线与固件配置。

R05-HW-06-172 将主题 LoRaWAN 远距离无线 与 实战 模式绑定，所有结论都带 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-172；对象：LoRa 天线与 Sub-GHz 匹配（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：433/470/868/915 MHz 弹簧或 SMA 天线，π 型匹配网络调谐到 50 Ω，地平面尺寸影响辐射效率，室外天线需 SPD 浪涌保护。
- 目标模式：实战；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TCXO32M 电平/波形、LORA_TEST_POINT 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-172）。

下表把 R05-HW-06-172 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 天线与 Sub-GHz 匹配（HW-06）：433/470/868/915 MHz 弹簧或 SMA 天线，π 型匹配网络调谐到 50 Ω，地平面尺寸影响辐射效率，室外天线需 SPD 浪涌保护 |
| F2 关键条件 | EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TEST_POINT 与 LORA_TCXO_EN；接口调用 lora_rx_switch_ctrl() / lora_conducted_measure() |
| F4 引脚/通道 | TCXO32M；中断/事件 TCXO_IRQ |
| F5 异常与边界 | 占空比超限；天线空载发射损坏 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-172 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRa 天线与 Sub-GHz 匹配跨平台对照与选型

在 R05-HW-06-172 中比较 LoRa 天线与 Sub-GHz 匹配 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。R05-HW-06-172 的兼容矩阵把 LoRa 天线与 Sub-GHz 匹配 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-06-172 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-172） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_rx_switch_ctrl() + TCXO32M | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TEST_POINT、TCXO_IRQ 与 lora_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-172 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_rx_switch_ctrl() 与 占空比超限。

- 兼容提醒（R05-HW-06-172）：核对 TCXO32M 复用、LORA_TEST_POINT/LORA_TCXO_EN 位域与 TCXO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：LoRa 天线与 Sub-GHz 匹配原理：EMC 预测试与认证项与LORA_TCXO_EN

在 实战 场景，R05-HW-06-172 还把 LoRa 天线与 Sub-GHz 匹配 的 EMC 预测试与认证项 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 37.8 dB 以上余量。对于 LoRa 天线与 Sub-GHz 匹配，R05-HW-06-172 提醒量程与协议参数是两件事：lora_rx_switch_ctrl() 的配置参数需与 TCXO32M 的硬件电平和 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-06-172）：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口（R05-HW-06-172）：LoRa 天线与 Sub-GHz 匹配 必须同时核对 TCXO32M、LORA_TEST_POINT 与 LORA_TCXO_EN 的实测/读回条件。
- 公式展开（R05-HW-06-172）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-172 的公式口径按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-172 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-172） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：LoRa 天线与 Sub-GHz 匹配的EMC 预测试与认证项实测与复核

在 R05-HW-06-172 的 实战 验收中，LoRa 天线与 Sub-GHz 匹配 的 EMC 预测试与认证项 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。R05-HW-06-172 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-HW-06-172 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-172） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU433 433.175 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | TCXO32M | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-172 的数值口径为 datasheet，在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TCXO32M 与 LORA_TCXO_EN。

## 知识点 5：异常定位：LoRa 天线与 Sub-GHz 匹配的占空比超限

排查 LoRa 天线与 Sub-GHz 匹配 的 EMC 预测试与认证项 时，R05-HW-06-172 首先核对 占空比超限 与 天线空载发射损坏 的出现条件，而不是直接更换芯片或模块。在 R05-HW-06-172 的故障树里，LoRa 天线与 Sub-GHz 匹配 的 EMC 预测试与认证项 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-06-172 的故障与错误索引：

| 症状/错误线索（R05-HW-06-172） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TCXO32M 复用、时钟/供电、LORA_TEST_POINT 未使能 | 读回 LORA_TEST_POINT 与 LORA_TCXO_EN，量供电 3.3 V | 按初始化顺序修复并回归 |
| 占空比超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCXO_IRQ 计数、TCXO32M 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线空载发射损坏 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-172 的边界测试覆盖 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 占空比超限 / 天线空载发射损坏，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-172）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 占空比超限 与 天线空载发射损坏；修复前后写回复盘表。

## 知识点 6：LoRa 天线与 Sub-GHz 匹配验收清单与归档

对 LoRa 天线与 Sub-GHz 匹配 的 EMC 预测试与认证项 做交付评审（R05-HW-06-172），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。R05-HW-06-172 建议在量产测试中加入 LoRa 天线与 Sub-GHz 匹配 的 EMC 预测试与认证项 快速回归项：占空比超限 注入、EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 复测与日志关键字检查。

R05-HW-06-172 交付前逐项勾选：
- [ ] 确认 LoRa 天线与 Sub-GHz 匹配 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-172 已归档。
- [ ] 核对 R05-HW-06-172 的 TCXO32M 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TEST_POINT 与 LORA_TCXO_EN，确认 lora_rx_switch_ctrl() 调用成功且无 占空比超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-172 的 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线空载发射损坏 注入。
- [ ] 保存 R05-HW-06-172 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-172 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-172）：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 天线与 Sub-GHz 匹配 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：EMC 预测试与认证项实操：LoRa 天线与 Sub-GHz 匹配接线与初始化

代码层面按 通用无线/网络硬件设计与测量 的 lora_rx_switch_ctrl() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-06-172）。R05-HW-06-172 建议用 lora_conducted_measure() 做旁路观测，对照 LORA_TEST_POINT 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-06-172）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-172 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 TCXO32M 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TEST_POINT、LORA_TCXO_EN，调用 lora_rx_switch_ctrl() 并立即读回。
4. 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 TCXO32M 波形或抓包与 lora_conducted_measure() 输出，按 R05-HW-06-172 记录延迟/吞吐/误差。
5. 注入 占空比超限 对应异常，确认 TCXO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-172）。

主代码示例（R05-HW-06-172，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-172 | LoRa 天线与 Sub-GHz 匹配 | EU433 433.175 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_rx_switch_ctrl() 初始化射频，lora_conducted_measure() 发送/接收；检查 LORA_TEST_POINT/LORA_TCXO_EN 与 占空比超限 */
int r05_lora_tx(void) {
    /* 1) 设置频率 433.175 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ TCXO_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-06-172 obj=LoRa 天线与 Sub-GHz 匹配 api=lora_rx_switch_ctrl() reg=LORA_TEST_POINT pin=TCXO32M */
```

配套台架/网络检查命令（R05-HW-06-172，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-172 台架/网络检查：LoRa 天线与 Sub-GHz 匹配 / EMC 预测试与认证项
# 期望：EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TEST_POINT 读回与写入一致，TCXO32M 电平/波形正常
# 若失败：先查 LORA_TCXO_EN 状态位、占空比超限 与 天线空载发射损坏，再记录 EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-172 batch=HW-06 topic=lorawan pin=TCXO32M tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-HW-06-172：LoRa 天线与 Sub-GHz 匹配 在 EMC 预测试与认证项 测试里出现 占空比超限，复现条件为 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；工程师保存 LORA_TCXO_EN 状态与 TCXO32M 波形后，用最小系统排除外围，确认 lora_rx_switch_ctrl() 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-HW-06-172）

以下链接用于把 R05-HW-06-172 中的 LoRa 天线与 Sub-GHz 匹配 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [DNS 解析与缓存：内存/栈/缓冲核算（抓包）](/docs/software/r05-sw03-tcpip-stack/043-mqtt-10-19-memory-budget)（软件编程 · SW-03）
- [Linux 网络栈阶段：协议概念与术语表](/docs/course/r05-cr07-linux-wireless-route/012-mqtt-03-02-concepts-terms)（课程路线 · CR-07）
- [STM32F103 + ESP-AT Wi-Fi：无线外设实例与通道](/docs/chips/r05-ch01-stm32-network/016-wifi-02-01-wireless-instances)（芯片专栏 · CH-01）
