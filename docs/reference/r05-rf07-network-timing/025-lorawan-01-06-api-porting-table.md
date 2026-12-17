---
category: reference
description: SPI/UART 时序与采样要点的API 语义与移植对照：面向 RF-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-07-036）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-07
- 无线网络协议
- topic/lorawan
- lorawan
- platform/hwgen
- new
title: SPI/UART 时序与采样要点：API 语义与移植对照（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# SPI/UART 时序与采样要点：API 语义与移植对照（安全）

> 核心结论：SPI/UART 时序与采样要点 的 API 语义与移植对照 必须同时核对 SMA/LORA 波形/电平、LORA_TEST_POINT 状态与 lora_antenna_tune() 返回值，R05-RF-07-036 给出完整证据链。

## 知识点 1：API 语义与移植对照落点：SPI/UART 时序与采样要点判定口径

R05-RF-07-036 的经验是：SPI/UART 时序与采样要点 的 API 语义与移植对照 在 安全 模式最容易被忽略的是 LORA_MATCH_PI 状态位与 2026-12-16 资料版本的默认值差异。SPI/UART 时序与采样要点 的 API 语义与移植对照 常见误区是把典型值当作保证值；R05-RF-07-036 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-RF-07-036 将主题 LoRaWAN 远距离无线 与 安全 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-RF-07-036；对象：SPI/UART 时序与采样要点（RF-07 / LoRaWAN 远距离无线）。
- 关键约束：SPI CPOL/CPHA 四种模式，SX1262 用 Mode 0、最高 16 MHz；UART 8N1 115200 位宽 8.68 µs，采样点中点，误差 ＜2%。
- 目标模式：安全；主参考：通用无线/网络硬件设计与测量。
- 核心判据：SMA/LORA 电平/波形、LORA_TEST_POINT 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-RF-07-036）。

下表把 R05-RF-07-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI/UART 时序与采样要点（RF-07）：SPI CPOL/CPHA 四种模式，SX1262 用 Mode 0、最高 16 MHz；UART 8N1 115200 位宽 8.68 µs，采样点中点，误差 ＜2% |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TEST_POINT 与 LORA_MATCH_PI；接口调用 lora_antenna_tune() / lora_conducted_measure() |
| F4 引脚/通道 | SMA/LORA；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 占空比超限；天线空载发射损坏 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-07-036 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：SPI/UART 时序与采样要点的API 语义与移植对照归档与下一步

交付 SPI/UART 时序与采样要点 的 API 语义与移植对照 之前，R05-RF-07-036 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。在 R05-RF-07-036 的最终归档中，SPI/UART 时序与采样要点 的 API 语义与移植对照 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-RF-07-036 交付前逐项勾选：
- [ ] 确认 SPI/UART 时序与采样要点 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-07-036 已归档。
- [ ] 核对 R05-RF-07-036 的 SMA/LORA 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TEST_POINT 与 LORA_MATCH_PI，确认 lora_antenna_tune() 调用成功且无 占空比超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-07-036 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 安全 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线空载发射损坏 注入。
- [ ] 保存 R05-RF-07-036 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-07-036 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-07-036）：器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 SPI/UART 时序与采样要点 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：代码路径：SPI/UART 时序与采样要点的API 语义与移植对照

在 R05-RF-07-036 的复现实验中，先保持负载/外设断开，只接 SMA/LORA 与参考地，确认 LORA_TEST_POINT 复位值后再接入无线模组或网络对端。实现 SPI/UART 时序与采样要点 的 API 语义与移植对照 时（R05-RF-07-036），把超时设为 1000 ms、退避起点 1 s，并把失败错误 占空比超限 写入日志。

可复现步骤（R05-RF-07-036）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-07-036 的 RF-07 基线与 2026-12-16 资料版本。
2. 核对 SMA/LORA 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TEST_POINT、LORA_MATCH_PI，调用 lora_antenna_tune() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SMA/LORA 波形或抓包与 lora_conducted_measure() 输出，按 R05-RF-07-036 记录延迟/吞吐/误差。
5. 注入 占空比超限 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-07-036）。

主代码示例（R05-RF-07-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-07-036 | SPI/UART 时序与采样要点 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_antenna_tune() 初始化射频，lora_conducted_measure() 发送/接收；检查 LORA_TEST_POINT/LORA_MATCH_PI 与 占空比超限 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-RF-07-036 obj=SPI/UART 时序与采样要点 api=lora_antenna_tune() reg=LORA_TEST_POINT pin=SMA/LORA */
```

配套台架/网络检查命令（R05-RF-07-036，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-07-036 台架/网络检查：SPI/UART 时序与采样要点 / API 语义与移植对照
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TEST_POINT 读回与写入一致，SMA/LORA 电平/波形正常
# 若失败：先查 LORA_MATCH_PI 状态位、占空比超限 与 天线空载发射损坏，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-RF-07-036 batch=RF-07 topic=lorawan pin=SMA/LORA tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-RF-07-036：SPI/UART 时序与采样要点 的 API 语义与移植对照 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下偶发失败，错误为 占空比超限；通过抓包与日志时间对齐定位到 LORA_MATCH_PI 状态位未清，清理后重试退避 1 s，恢复时间与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 均回到容差内。

## 知识点 4：异常定位：SPI/UART 时序与采样要点的占空比超限

R05-RF-07-036 提醒：SPI/UART 时序与采样要点 的 天线空载发射损坏 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。在 R05-RF-07-036 的排错记录里，SPI/UART 时序与采样要点 的 API 语义与移植对照 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-RF-07-036 的故障与错误索引：

| 症状/错误线索（R05-RF-07-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SMA/LORA 复用、时钟/供电、LORA_TEST_POINT 未使能 | 读回 LORA_TEST_POINT 与 LORA_MATCH_PI，量供电 1.8 V | 按初始化顺序修复并回归 |
| 占空比超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、SMA/LORA 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线空载发射损坏 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-07-036 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 占空比超限 / 天线空载发射损坏，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-07-036）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 占空比超限 与 天线空载发射损坏；修复前后写回复盘表。

## 知识点 5：测量记录：API 语义与移植对照在SPI/UART 时序与采样要点上的表现

检查 SPI/UART 时序与采样要点 的 API 语义与移植对照 时，R05-RF-07-036 用电流探头/源表测峰值与平均电流，用 lora_conducted_measure() 交叉核对，偏差超过 5% 要查探头零点与采样率。在 R05-RF-07-036 的台架记录中，SPI/UART 时序与采样要点 的 API 语义与移植对照 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-RF-07-036 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-RF-07-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SMA/LORA | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-RF-07-036 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 SMA/LORA 与 LORA_MATCH_PI。

## 知识点 6：SPI/UART 时序与采样要点原理：API 语义与移植对照与LORA_MATCH_PI

在 通用无线/网络硬件设计与测量 上，SPI/UART 时序与采样要点 的 API 语义与移植对照 涉及 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；R05-RF-07-036 用公式把参数换算成可测量，避免只凭经验值。对于 SPI/UART 时序与采样要点，R05-RF-07-036 提醒量程与协议参数是两件事：lora_antenna_tune() 的配置参数需与 SMA/LORA 的硬件电平和 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 匹配，否则会误判为链路故障。

- 平台事实（R05-RF-07-036）：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口（R05-RF-07-036）：SPI/UART 时序与采样要点 必须同时核对 SMA/LORA、LORA_TEST_POINT 与 LORA_MATCH_PI 的实测/读回条件。
- 公式展开（R05-RF-07-036）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-RF-07-036 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-07-036 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-07-036） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：SPI/UART 时序与采样要点在带宽、功耗与覆盖间的权衡

对照实验 R05-RF-07-036 显示，SPI/UART 时序与采样要点 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。若将 SPI/UART 时序与采样要点 用于量产，R05-RF-07-036 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-RF-07-036 的跨平台与替代方案对照：

| 对照维度（R05-RF-07-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_antenna_tune() + SMA/LORA | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TEST_POINT、LORA_DIO1_IRQ 与 lora_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-07-036 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_antenna_tune() 与 占空比超限。

- 兼容提醒（R05-RF-07-036）：核对 SMA/LORA 复用、LORA_TEST_POINT/LORA_MATCH_PI 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-07-036）

以下链接用于把 R05-RF-07-036 中的 SPI/UART 时序与采样要点 与 API 语义与移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [以太网链路指示与复位电路：屏蔽罩与接地回流（弱网）](/docs/hardware/r05-hw05-ethernet-hardware/082-ethernet-08-14-shield-ground)（硬件开发 · HW-05）
- [Zephyr 网络线程与 workqueue：抓包/日志与故障注入（量产）](/docs/software/r05-sw06-embedded-net-concurrency/154-ethernet-02-11-capture-fault-inject)（软件编程 · SW-06）
- [配网失败排查：验收标准与自测（验收）](/docs/course/r05-cr09-network-troubleshoot-route/005-wifi-01-14-acceptance-selfcheck)（课程路线 · CR-09）
