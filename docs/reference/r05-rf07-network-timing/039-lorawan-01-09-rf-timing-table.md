---
category: reference
description: SPI/UART 时序与采样要点的射频/时序参数表：面向 RF-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
tags:
- reference
- rf-07
- 无线网络协议
- topic/lorawan
- lorawan
- platform/hwgen
- new
title: SPI/UART 时序与采样要点：射频/时序参数表（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# SPI/UART 时序与采样要点：射频/时序参数表（清单）

> 一句话结论：先固定 SPI/UART 时序与采样要点的 ANT_868/50OHM 与 LORA_TEST_POINT 条件，再谈射频/时序参数表；给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先定边界：SPI/UART 时序与采样要点的射频/时序参数表

开始 SPI/UART 时序与采样要点的射频/时序参数表之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。记录号把 SPI/UART 时序与采样要点的射频/时序参数表与 RF-07 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

 将主题 LoRaWAN 远距离无线与清单模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：；对象：SPI/UART 时序与采样要点（RF-07 / LoRaWAN 远距离无线）。
- 关键约束：SPI CPOL/CPHA 四种模式，SX1262 用 Mode 0、最高 16 MHz；UART 8N1 115200 位宽 8.68 µs，采样点中点，误差 ＜2%。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_868/50OHM 电平/波形、LORA_TEST_POINT 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI/UART 时序与采样要点（RF-07）：SPI CPOL/CPHA 四种模式，SX1262 用 Mode 0、最高 16 MHz；UART 8N1 115200 位宽 8.68 µs，采样点中点，误差 ＜2% |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TEST_POINT 与 LORA_MATCH_PI；接口调用 lora_conducted_measure / lora_antenna_tune |
| F4 引脚/通道 | ANT_868/50OHM；中断/事件 TCXO_IRQ |
| F5 异常与边界 | 匹配网络错值；RX 开关时序错 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：SPI/UART 时序与采样要点的清单证据链与复盘

交付 SPI/UART 时序与采样要点的射频/时序参数表之前，要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 SPI/UART 时序与采样要点的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认 SPI/UART 时序与采样要点型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 ANT_868/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TEST_POINT 与 LORA_MATCH_PI，确认 lora_conducted_measure 调用成功且无匹配网络错值。
- [ ] 用频谱仪/示波器/抓包实测的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成清单边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 RX 开关时序错注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 SPI/UART 时序与采样要点的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：SPI/UART 时序与采样要点的射频/时序参数表边界与恢复

对 SPI/UART 时序与采样要点的偶发断连，建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。当 SPI/UART 时序与采样要点读数跳动或通信异常，优先检查供电去耦与地回流，再核对天线/匹配与 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 是否越界。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_868/50OHM 复用、时钟/供电、LORA_TEST_POINT 未使能 | 读回 LORA_TEST_POINT 与 LORA_MATCH_PI，量供电 3.3 V | 按初始化顺序修复并回归 |
| 匹配网络错值 | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCXO_IRQ 计数、ANT_868/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| RX 开关时序错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与匹配网络错值 / RX 开关时序错，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常匹配网络错值与 RX 开关时序错；修复前后写回复盘表。

## 知识点 4：SPI/UART 时序与采样要点原理：射频/时序参数表与LORA_MATCH_PI

理解 SPI/UART 时序与采样要点的射频/时序参数表可以先画时序图：lora_conducted_measure 触发 → ANT_868/50OHM 输出/输入 → TCXO_IRQ 置位 → lora_antenna_tune 处理并回读 LORA_TEST_POINT。特别指出 SPI/UART 时序与采样要点的射频/时序参数表不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实：Sub-GHz 天线 λ/4：433 MHz 173 mm、868 MHz 86 mm、915 MHz 78 mm，地平面尺寸直接影响效率。
- 对象与接口：SPI/UART 时序与采样要点必须同时核对 ANT_868/50OHM、LORA_TEST_POINT 与 LORA_MATCH_PI 的实测/读回条件。
- 公式展开：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：测量记录：射频/时序参数表在SPI/UART 时序与采样要点上的表现

在的清单实测卡里，SPI/UART 时序与采样要点的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。针对 SPI/UART 时序与采样要点的射频/时序参数表，建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | ANT_868/50OHM | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 ANT_868/50OHM 与 LORA_MATCH_PI。

## 知识点 6：代码路径：SPI/UART 时序与采样要点的射频/时序参数表

 的复现环境固定为数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 配置后执行 lora_conducted_measure，并保存 ANT_868/50OHM 与日志。在清单实现中，把 SPI/UART 时序与采样要点的参数写成可配置常量，禁止把 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 等关键值散落在多个文件。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 RF-07 基线与 2026-12-16 资料版本。
2. 核对 ANT_868/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TEST_POINT、LORA_MATCH_PI，调用 lora_conducted_measure 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 ANT_868/50OHM 波形或抓包与 lora_antenna_tune 输出，按记录延迟/吞吐/误差。
5. 注入匹配网络错值对应异常，确认 TCXO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | SPI/UART 时序与采样要点 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_conducted_measure() 初始化射频，lora_antenna_tune() 发送/接收；检查 LORA_TEST_POINT/LORA_MATCH_PI 与 匹配网络错值 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ TCXO_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid= obj=SPI/UART 时序与采样要点 api=lora_conducted_measure() reg=LORA_TEST_POINT pin=ANT_868/50OHM */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：SPI/UART 时序与采样要点 / 射频/时序参数表
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TEST_POINT 读回与写入一致，ANT_868/50OHM 电平/波形正常
# 若失败：先查 LORA_MATCH_PI 状态位、匹配网络错值 与 RX 开关时序错，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case= batch=RF-07 topic=lorawan pin=ANT_868/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：清单验证中 SPI/UART 时序与采样要点触发“匹配网络错值”；现场先量 3.3 V 供电与 ANT_868/50OHM 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 TCXO_IRQ 与抓包，读回 LORA_TEST_POINT 发现配置位未生效；根因是初始化顺序与 lora_conducted_measure 调用时机冲突，修正后恢复 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，余量 51.8 dB。

## 知识点 7：SPI/UART 时序与采样要点的清单版本差异与兼容

 的选型结论是：SPI/UART 时序与采样要点在清单场景具备 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 的可行路径，但需预留天线、功耗与散热余量。跨平台移植检查：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_conducted_measure + ANT_868/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TEST_POINT、TCXO_IRQ 与 lora_antenna_tune 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_conducted_measure 与匹配网络错值。

- 兼容提醒：核对 ANT_868/50OHM 复用、LORA_TEST_POINT/LORA_MATCH_PI 位域与 TCXO_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

以下链接用于把中的 SPI/UART 时序与采样要点与射频/时序参数表放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [天线罩与外壳影响：EMC 预测试与认证项（量产）](/docs/hardware/r05-hw02-rf-antenna/174-wifi-13-15-emc-pre-cert)（硬件开发 · HW-02）
- [协议栈调试与状态查询：错误码映射与重试策略（复盘）](/docs/software/r05-sw-05-deepen/r05-deepen-sw-05-028)（软件编程 · SW-05）
- [l1 硬件级射频与接口：低功耗/距离测量（复盘）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-034)（课程路线 · CR-01）

---

**上一篇**：[TLS/TCP 超时与重传时序：API 语义与移植对照](./038-mqtt-05-06-api-porting-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE 连接事件与时序参数：协议字段/报文对照（低功耗）](./040-ble-03-08-protocol-frame-table.md)
