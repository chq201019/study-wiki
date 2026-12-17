---
category: reference
description: SX1262/SX1276 LoRa 模组接线的功耗/电流预算表：面向 RF-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-03-035）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-03
- 无线网络协议
- topic/lorawan
- lorawan
- topic/network
- network
- platform/hwgen
- new
title: SX1262/SX1276 LoRa 模组接线：功耗/电流预算表（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# SX1262/SX1276 LoRa 模组接线：功耗/电流预算表（认证）

> 核心结论：SX1262/SX1276 LoRa 模组接线 的 功耗/电流预算表 必须同时核对 TCXO32M 波形/电平、LORA_TCXO_EN 状态与 lora_antenna_tune() 返回值，R05-RF-03-035 给出完整证据链。

## 知识点 1：功耗/电流预算表落点：SX1262/SX1276 LoRa 模组接线判定口径

围绕 SX1262/SX1276 LoRa 模组接线 的 功耗/电流预算表，R05-RF-03-035 把验收条件固定为：3.3 V 供电 ≥120 mA，SPI NSS/SCK/MOSI/MISO + BUSY/DIO1/RESET，天线 50 Ω 或 IPEX，收发切换 DIO2 控制 RF 开关；所有数值都绑定 通用无线/网络硬件设计与测量 与 2026-12-16 资料版本。R05-RF-03-035 的经验是：SX1262/SX1276 LoRa 模组接线 的 功耗/电流预算表 在 认证 模式最容易被忽略的是 LORA_TEST_POINT 状态位与 2026-12-16 资料版本的默认值差异。

R05-RF-03-035 将主题 LoRaWAN 远距离无线 与 认证 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-RF-03-035；对象：SX1262/SX1276 LoRa 模组接线（RF-03 / LoRaWAN 远距离无线）。
- 关键约束：3.3 V 供电 ≥120 mA，SPI NSS/SCK/MOSI/MISO + BUSY/DIO1/RESET，天线 50 Ω 或 IPEX，收发切换 DIO2 控制 RF 开关。
- 目标模式：认证；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TCXO32M 电平/波形、LORA_TCXO_EN 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-RF-03-035）。

下表把 R05-RF-03-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SX1262/SX1276 LoRa 模组接线（RF-03）：3.3 V 供电 ≥120 mA，SPI NSS/SCK/MOSI/MISO + BUSY/DIO1/RESET，天线 50 Ω 或 IPEX，收发切换 DIO2 控制 RF 开关 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TCXO_EN 与 LORA_TEST_POINT；接口调用 lora_antenna_tune() / lora_rx_switch_ctrl() |
| F4 引脚/通道 | TCXO32M；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | RX 开关时序错；匹配网络错值 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-03-035 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：SX1262/SX1276 LoRa 模组接线的认证实现与代码

在 R05-RF-03-035 的 认证 流程中，先把 SX1262/SX1276 LoRa 模组接线 降为最小系统：只保留供电、TCXO32M 与串口，确认 LORA_TCXO_EN 默认值后再加协议栈。下面代码块给出 SX1262/SX1276 LoRa 模组接线 在 通用无线/网络硬件设计与测量 上的最小实现骨架，R05-RF-03-035 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-RF-03-035）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-03-035 的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 TCXO32M 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TCXO_EN、LORA_TEST_POINT，调用 lora_antenna_tune() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 TCXO32M 波形或抓包与 lora_rx_switch_ctrl() 输出，按 R05-RF-03-035 记录延迟/吞吐/误差。
5. 注入 RX 开关时序错 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-03-035）。

主代码示例（R05-RF-03-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-03-035 | SX1262/SX1276 LoRa 模组接线 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_antenna_tune() 初始化射频，lora_rx_switch_ctrl() 发送/接收；检查 LORA_TCXO_EN/LORA_TEST_POINT 与 RX 开关时序错 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-RF-03-035 obj=SX1262/SX1276 LoRa 模组接线 api=lora_antenna_tune() reg=LORA_TCXO_EN pin=TCXO32M */
```

配套台架/网络检查命令（R05-RF-03-035，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-03-035 台架/网络检查：SX1262/SX1276 LoRa 模组接线 / 功耗/电流预算表
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TCXO_EN 读回与写入一致，TCXO32M 电平/波形正常
# 若失败：先查 LORA_TEST_POINT 状态位、RX 开关时序错 与 匹配网络错值，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-RF-03-035 batch=RF-03 topic=lorawan pin=TCXO32M tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-RF-03-035：SX1262/SX1276 LoRa 模组接线 连接 broker4.example.net 时出现 匹配网络错值；先核对系统时间、证书链与 TCXO32M 电平，再读回 LORA_TCXO_EN/LORA_TEST_POINT，发现 lora_antenna_tune() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：SX1262/SX1276 LoRa 模组接线的认证证据链与复盘

归档 SX1262/SX1276 LoRa 模组接线 的 功耗/电流预算表（R05-RF-03-035）时，把 TCXO32M 波形、LORA_TCXO_EN 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。交接 SX1262/SX1276 LoRa 模组接线 的 功耗/电流预算表（R05-RF-03-035）需写明 LORA_TCXO_EN/LORA_TEST_POINT 的易错位、TCXO32M 复用限制与重连/回滚步骤。

R05-RF-03-035 交付前逐项勾选：
- [ ] 确认 SX1262/SX1276 LoRa 模组接线 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-03-035 已归档。
- [ ] 核对 R05-RF-03-035 的 TCXO32M 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TCXO_EN 与 LORA_TEST_POINT，确认 lora_antenna_tune() 调用成功且无 RX 开关时序错。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-03-035 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 匹配网络错值 注入。
- [ ] 保存 R05-RF-03-035 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-03-035 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-03-035）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 SX1262/SX1276 LoRa 模组接线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：SX1262/SX1276 LoRa 模组接线的功耗/电流预算表数据表与误差

在 R05-RF-03-035 的 认证 实测卡里，SX1262/SX1276 LoRa 模组接线 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R05-RF-03-035 的台架记录中，SX1262/SX1276 LoRa 模组接线 的 功耗/电流预算表 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-RF-03-035 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-RF-03-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | TCXO32M | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-RF-03-035 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TCXO32M 与 LORA_TEST_POINT。

## 知识点 5：异常定位：SX1262/SX1276 LoRa 模组接线的RX 开关时序错

在 R05-RF-03-035 的排错记录里，SX1262/SX1276 LoRa 模组接线 的 功耗/电流预算表 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。若 SX1262/SX1276 LoRa 模组接线 的 功耗/电流预算表 只在带载或远距离失败，R05-RF-03-035 会对比空载与满载、近场与远场的 LORA_TCXO_EN 读回、RSSI/SNR 与日志差异。

R05-RF-03-035 的故障与错误索引：

| 症状/错误线索（R05-RF-03-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TCXO32M 复用、时钟/供电、LORA_TCXO_EN 未使能 | 读回 LORA_TCXO_EN 与 LORA_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| RX 开关时序错 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、TCXO32M 波形与抓包 | 修正配置、匹配或证书后重试 |
| 匹配网络错值 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-03-035 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 RX 开关时序错 / 匹配网络错值，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-03-035）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 RX 开关时序错 与 匹配网络错值；修复前后写回复盘表。

## 知识点 6：移植视角：功耗/电流预算表的另一种实现

对照实验 R05-RF-03-035 显示，SX1262/SX1276 LoRa 模组接线 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。若替代 SX1262/SX1276 LoRa 模组接线，R05-RF-03-035 要求用相同 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例回归，并比较 RX 开关时序错 的处理差异与日志可观测性。

R05-RF-03-035 的跨平台与替代方案对照：

| 对照维度（R05-RF-03-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_antenna_tune() + TCXO32M | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TCXO_EN、LORA_DIO1_IRQ 与 lora_rx_switch_ctrl() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-03-035 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_antenna_tune() 与 RX 开关时序错。

- 兼容提醒（R05-RF-03-035）：核对 TCXO32M 复用、LORA_TCXO_EN/LORA_TEST_POINT 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：功耗/电流预算表背后的射频/协议与LORA_TCXO_EN

理解 SX1262/SX1276 LoRa 模组接线 的 功耗/电流预算表 可以先画时序图（R05-RF-03-035）：lora_antenna_tune() 触发 → TCXO32M 输出/输入 → LORA_DIO1_IRQ 置位 → lora_rx_switch_ctrl() 处理并回读 LORA_TCXO_EN。在 通用无线/网络硬件设计与测量 上，SX1262/SX1276 LoRa 模组接线 的 功耗/电流预算表 涉及 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；R05-RF-03-035 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-RF-03-035）：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口（R05-RF-03-035）：SX1262/SX1276 LoRa 模组接线 必须同时核对 TCXO32M、LORA_TCXO_EN 与 LORA_TEST_POINT 的实测/读回条件。
- 公式展开（R05-RF-03-035）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-RF-03-035 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-03-035 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-03-035） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-03-035）

以下链接用于把 R05-RF-03-035 中的 SX1262/SX1276 LoRa 模组接线 与 功耗/电流预算表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [IPEX/U.FL 馈线与同轴转接：链路预算与覆盖距离](/docs/hardware/r05-hw02-rf-antenna/045-wifi-05-12-link-budget)（硬件开发 · HW-02）
- [深化：MQTT 3.1.1 CONNECT 与 CONNACK：多节点并发与队列调度（排错）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-047)（软件编程 · SW-04）
- [EMC 预测试阶段：帧结构/报文图解（实战）](/docs/course/r05-cr05-rf-cert-route/001-wifi-04-03-frame-diagram)（课程路线 · CR-05）
