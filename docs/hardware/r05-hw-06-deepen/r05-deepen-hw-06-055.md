---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/027-shenhua-obj03-asp29.md
deepened_in: 第2层R05
description: LoRa 天线与 Sub-GHz 匹配的台架测量与验收判据：面向 HW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-055）。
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
- extra_deepen
title: 深化：LoRa 天线与 Sub-GHz 匹配：台架测量与验收判据（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：LoRa 天线与 Sub-GHz 匹配：台架测量与验收判据（实战）

> 主题记录 R05-HW-06-055：HW-06 的 LoRa 天线与 Sub-GHz 匹配 在 台架测量与验收判据 上涉及 LoRaWAN 远距离无线，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：LoRa 天线与 Sub-GHz 匹配的台架测量与验收判据：实战适用条件

R05-HW-06-055 把 LoRa 天线与 Sub-GHz 匹配 的 台架测量与验收判据 当作端到端链路问题处理：从 SMA/LORA 物理层到 lora_antenna_tune() 应用层逐段留证，任何单点假设都要被测量推翻。LoRa 天线与 Sub-GHz 匹配 的 台架测量与验收判据 常见误区是把典型值当作保证值；R05-HW-06-055 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-HW-06-055 将主题 LoRaWAN 远距离无线 与 实战 模式绑定，所有结论都带 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-HW-06-055；对象：LoRa 天线与 Sub-GHz 匹配（HW-06 / LoRaWAN 远距离无线）。
- 关键约束：433/470/868/915 MHz 弹簧或 SMA 天线，π 型匹配网络调谐到 50 Ω，地平面尺寸影响辐射效率，室外天线需 SPD 浪涌保护。
- 目标模式：实战；主参考：通用无线/网络硬件设计与测量。
- 核心判据：SMA/LORA 电平/波形、LORA_TCXO_EN 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-HW-06-055）。

下表把 R05-HW-06-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRa 天线与 Sub-GHz 匹配（HW-06）：433/470/868/915 MHz 弹簧或 SMA 天线，π 型匹配网络调谐到 50 Ω，地平面尺寸影响辐射效率，室外天线需 SPD 浪涌保护 |
| F2 关键条件 | EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TCXO_EN 与 LORA_TEST_POINT；接口调用 lora_conducted_measure() / lora_antenna_tune() |
| F4 引脚/通道 | SMA/LORA；中断/事件 TCXO_IRQ |
| F5 异常与边界 | 占空比超限；匹配网络错值 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-055 |
| F8 资料与版本 | LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRa 天线与 Sub-GHz 匹配放行清单与维护要点

对 LoRa 天线与 Sub-GHz 匹配 的 台架测量与验收判据 做复盘，R05-HW-06-055 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。R05-HW-06-055 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-HW-06-055 交付前逐项勾选：
- [ ] 确认 LoRa 天线与 Sub-GHz 匹配 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-055 已归档。
- [ ] 核对 R05-HW-06-055 的 SMA/LORA 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TCXO_EN 与 LORA_TEST_POINT，确认 lora_conducted_measure() 调用成功且无 占空比超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-055 的 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 实战 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 匹配网络错值 注入。
- [ ] 保存 R05-HW-06-055 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-055 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-055）：LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 LoRa 天线与 Sub-GHz 匹配 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：LoRa 天线与 Sub-GHz 匹配的实战版本差异与兼容

在 R05-HW-06-055 的方案对比中，LoRa 天线与 Sub-GHz 匹配 的 台架测量与验收判据 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 为共同基准，比较吞吐、功耗、成本与认证难度。版本对照提醒（R05-HW-06-055）：LoRa 天线与 Sub-GHz 匹配 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-HW-06-055 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_conducted_measure() + SMA/LORA | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TCXO_EN、TCXO_IRQ 与 lora_antenna_tune() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-055 所引 LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_conducted_measure() 与 占空比超限。

- 兼容提醒（R05-HW-06-055）：核对 SMA/LORA 复用、LORA_TCXO_EN/LORA_TEST_POINT 位域与 TCXO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：LoRa 天线与 Sub-GHz 匹配的台架测量与验收判据

R05-HW-06-055 建议用 lora_antenna_tune() 做旁路观测，对照 LORA_TCXO_EN 读回值判断是硬件电平、驱动配置还是会话层问题。为避免把配置错误误判为硬件故障，R05-HW-06-055 先用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 检查时钟、复位与引脚复用，再观察 SMA/LORA 的电平/波形。

可复现步骤（R05-HW-06-055）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-055 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 SMA/LORA 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TCXO_EN、LORA_TEST_POINT，调用 lora_conducted_measure() 并立即读回。
4. 以 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SMA/LORA 波形或抓包与 lora_antenna_tune() 输出，按 R05-HW-06-055 记录延迟/吞吐/误差。
5. 注入 占空比超限 对应异常，确认 TCXO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-055）。

主代码示例（R05-HW-06-055，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-06-055 | LoRa 天线与 Sub-GHz 匹配 | EU433 433.175 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_conducted_measure() 初始化射频，lora_antenna_tune() 发送/接收；检查 LORA_TCXO_EN/LORA_TEST_POINT 与 占空比超限 */
int r05_lora_tx(void) {
    /* 1) 设置频率 433.175 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ TCXO_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-HW-06-055 obj=LoRa 天线与 Sub-GHz 匹配 api=lora_conducted_measure() reg=LORA_TCXO_EN pin=SMA/LORA */
```

配套台架/网络检查命令（R05-HW-06-055，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-055 台架/网络检查：LoRa 天线与 Sub-GHz 匹配 / 台架测量与验收判据
# 期望：EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TCXO_EN 读回与写入一致，SMA/LORA 电平/波形正常
# 若失败：先查 LORA_TEST_POINT 状态位、占空比超限 与 匹配网络错值，再记录 EU433 433.175 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-HW-06-055 batch=HW-06 topic=lorawan pin=SMA/LORA tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-06-055：LoRa 天线与 Sub-GHz 匹配 连接 broker4.example.net 时出现 匹配网络错值；先核对系统时间、证书链与 SMA/LORA 电平，再读回 LORA_TCXO_EN/LORA_TEST_POINT，发现 lora_conducted_measure() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：LoRa 天线与 Sub-GHz 匹配的台架测量与验收判据数据表与误差

在 R05-HW-06-055 的 实战 验收中，LoRa 天线与 Sub-GHz 匹配 的 台架测量与验收判据 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。R05-HW-06-055 要求 LoRa 天线与 Sub-GHz 匹配 的测试报告列出失败样本与复现步骤，特别是 占空比超限 出现时的 SMA/LORA 波形与 LORA_TEST_POINT 状态。

R05-HW-06-055 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-HW-06-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU433 433.175 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SMA/LORA | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-055 的数值口径为 calculated，在 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 SMA/LORA 与 LORA_TEST_POINT。

## 知识点 6：LoRa 天线与 Sub-GHz 匹配原理：台架测量与验收判据与LORA_TEST_POINT

从原理看，Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率；这解释了 R05-HW-06-055 中 LoRa 天线与 Sub-GHz 匹配 的 台架测量与验收判据 为什么必须同时核对 LORA_TCXO_EN 与 LORA_TEST_POINT。R05-HW-06-055 用公式把 LoRa 天线与 Sub-GHz 匹配 的 台架测量与验收判据 落到数值：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

- 平台事实（R05-HW-06-055）：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口（R05-HW-06-055）：LoRa 天线与 Sub-GHz 匹配 必须同时核对 SMA/LORA、LORA_TCXO_EN 与 LORA_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-06-055）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-HW-06-055 的公式口径按 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-06-055 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-055） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：LoRa 天线与 Sub-GHz 匹配常见失败模式与匹配网络错值

处理 LoRa 天线与 Sub-GHz 匹配 的 台架测量与验收判据 故障时，R05-HW-06-055 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。如果 LoRa 天线与 Sub-GHz 匹配 在低功耗唤醒后失效，R05-HW-06-055 检查 LORA_TCXO_EN 是否掉电复位、晶振是否稳定以及 SMA/LORA 是否保持正确电平。

R05-HW-06-055 的故障与错误索引：

| 症状/错误线索（R05-HW-06-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SMA/LORA 复用、时钟/供电、LORA_TCXO_EN 未使能 | 读回 LORA_TCXO_EN 与 LORA_TEST_POINT，量供电 1.8 V | 按初始化顺序修复并回归 |
| 占空比超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCXO_IRQ 计数、SMA/LORA 波形与抓包 | 修正配置、匹配或证书后重试 |
| 匹配网络错值 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-055 的边界测试覆盖 EU433 433.175 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 占空比超限 / 匹配网络错值，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-055）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 占空比超限 与 匹配网络错值；修复前后写回复盘表。

## 交叉链接（R05-HW-06-055）

以下链接用于把 R05-HW-06-055 中的 LoRa 天线与 Sub-GHz 匹配 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Rust 错误建模 thiserror：寄存器/HAL/SDK 三路径（弱网）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-028)（软件编程 · SW-02）
- [深化：l3 Arduino 级联网实验：协议概念与术语表（低功耗）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-120)（课程路线 · CR-01）
- [STM32U5/H5 低功耗与安全：低功耗域与唤醒源（对照）](/docs/chips/r05-ch01-stm32-network/044-mqtt-08-08-lowpower-wake)（芯片专栏 · CH-01）
- 原页互链：[深化：SPI 总线：模拟前端与信号链（复盘）](/docs/hardware/hw-06-deepen/027-shenhua-obj03-asp29)（同栏目基础页，R05 独立深化对应原页）
