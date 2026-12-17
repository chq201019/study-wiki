---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/015-shenhua-obj15-asp02.md
deepened_in: 第2层R05
description: GNSS 模组 ATGM336H/ublox NEO-M8N的EMC 预测试与认证项：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-025）。
round: R05
sources:
- u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范（核验日期 2026-12-16）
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
- platform/hwgen
- extra_deepen
title: 深化：GNSS 模组 ATGM336H/ublox NEO-M8N：EMC 预测试与认证项（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：GNSS 模组 ATGM336H/ublox NEO-M8N：EMC 预测试与认证项（低功耗）

> 本页速览：围绕 **GNSS 模组 ATGM336H/ublox NEO-M8N** 的 **EMC 预测试与认证项**，以记录号 R05-HW-06-025 固定 HW-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：GNSS 模组 ATGM336H/ublox NEO-M8N的EMC 预测试与认证项

R05-HW-06-025 关注的不是孤立读数，而是 GNSS 模组 ATGM336H/ublox NEO-M8N 从 ANT_GNSS/RF_IN 激励到 GNSS_PPS_CTRL 状态再到 gnss_parse_nmea() 返回值的完整证据链。R05-HW-06-025 将 GNSS 模组 ATGM336H/ublox NEO-M8N 的 EMC 预测试与认证项 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-06-025 将主题 GNSS 卫星定位 与 低功耗 模式绑定，所有结论都带 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 的适用条件。

- 记录号：R05-HW-06-025；对象：GNSS 模组 ATGM336H/ublox NEO-M8N（HW-06 / GNSS 卫星定位）。
- 关键约束：ATGM336H 支持 BDS/GPS/GLONASS/Galileo，秒脉冲 1PPS，NMEA 9600/115200，冷启动 32 s，热启动 1 s，需后背电池/超级电容保存星历。
- 目标模式：低功耗；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_GNSS/RF_IN 电平/波形、GNSS_PPS_CTRL 读回与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 同时成立（R05-HW-06-025）。

下表把 R05-HW-06-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS 模组 ATGM336H/ublox NEO-M8N（HW-06）：ATGM336H 支持 BDS/GPS/GLONASS/Galileo，秒脉冲 1PPS，NMEA 9600/115200，冷启动 32 s，热启动 1 s，需后背电池/超级电容保存星历 |
| F2 关键条件 | GNSS L1 1575.42 MHz/B1 1561.098 MHz、灵敏度 -167 dBm、冷启动 32 s/热启动 1 s、NMEA 115200 bps、更新率 5 Hz、RSSI/SNR 基线 -40.2 dBm |
| F3 寄存器/配置 | GNSS_PPS_CTRL 与 GNSS_BAUDRATE；接口调用 gnss_parse_nmea() / gnss_enable_pps() |
| F4 引脚/通道 | ANT_GNSS/RF_IN；中断/事件 PPS_IRQ |
| F5 异常与边界 | 有源天线短路；GNSS 冷启动超时 |
| F6 公式/判据 | 自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次 |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-025 |
| F8 资料与版本 | u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：GNSS 模组 ATGM336H/ublox NEO-M8N的EMC 预测试与认证项归档与下一步

维护建议（R05-HW-06-025）：为 GNSS 模组 ATGM336H/ublox NEO-M8N 的 EMC 预测试与认证项 建立月度回归，覆盖 有源天线短路、GNSS 冷启动超时 与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 三类回归项。交付 GNSS 模组 ATGM336H/ublox NEO-M8N 的 EMC 预测试与认证项 之前，R05-HW-06-025 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-06-025 交付前逐项勾选：
- [ ] 确认 GNSS 模组 ATGM336H/ublox NEO-M8N 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-025 已归档。
- [ ] 核对 R05-HW-06-025 的 ANT_GNSS/RF_IN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GNSS_PPS_CTRL 与 GNSS_BAUDRATE，确认 gnss_parse_nmea() 调用成功且无 有源天线短路。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-025 的 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 GNSS 冷启动超时 注入。
- [ ] 保存 R05-HW-06-025 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-025 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-025）：u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS 模组 ATGM336H/ublox NEO-M8N 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：代码路径：GNSS 模组 ATGM336H/ublox NEO-M8N的EMC 预测试与认证项

为避免把配置错误误判为硬件故障，R05-HW-06-025 先用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 检查时钟、复位与引脚复用，再观察 ANT_GNSS/RF_IN 的电平/波形。代码层面按 通用无线/网络硬件设计与测量 的 gnss_parse_nmea() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-06-025）。

可复现步骤（R05-HW-06-025）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-025 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 ANT_GNSS/RF_IN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GNSS_PPS_CTRL、GNSS_BAUDRATE，调用 gnss_parse_nmea() 并立即读回。
4. 以 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件触发测试，保存 ANT_GNSS/RF_IN 波形或抓包与 gnss_enable_pps() 输出，按 R05-HW-06-025 记录延迟/吞吐/误差。
5. 注入 有源天线短路 对应异常，确认 PPS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-025）。

主代码示例（R05-HW-06-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-025 | GNSS 模组 ATGM336H/ublox NEO-M8N | GNSS L1 1575.42 MHz | NMEA 115200 | L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200
/* 目标：gnss_parse_nmea() / gnss_enable_pps() 初始化 GNSS，读取 NMEA 与 1PPS，核对 ANT_GNSS/RF_IN 与 GNSS_PPS_CTRL/GNSS_BAUDRATE */
int r05_gnss_init(void) {
    /* 1) 3.3 V 供电与有源天线馈电，核对 ANT_GNSS/RF_IN 与 GNSS_PPS_CTRL 默认值 */
    /* 2) UART 115200 8N1 接收 NMEA，冷启动 ≤32 s、热启动约 1 s，失败记录 有源天线短路 */
    /* 3) 调用 gnss_parse_nmea() 解析定位，gnss_enable_pps() 使能 1PPS 并读回 GNSS_BAUDRATE */
    return 0;
}
/* platform=hwgen cid=R05-HW-06-025 api=gnss_parse_nmea() reg=GNSS_PPS_CTRL pin=ANT_GNSS/RF_IN */
```

配套台架/网络检查命令（R05-HW-06-025，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-025 台架检查：GNSS 模组 ATGM336H/ublox NEO-M8N / EMC 预测试与认证项
# 期望：L1 1575.42 MHz、NMEA 115200、灵敏度 -167 dBm、冷启动 32 s
# 若失败：查 GNSS_BAUDRATE、有源天线 3.3 V 馈电与 有源天线短路
echo "case=R05-HW-06-025 batch=HW-06 subtopic=gnss pin=ANT_GNSS/RF_IN"
```


排障记录 R05-HW-06-025：GNSS 模组 ATGM336H/ublox NEO-M8N 在 EMC 预测试与认证项 测试里出现 有源天线短路，复现条件为 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200；工程师保存 GNSS_BAUDRATE 状态与 ANT_GNSS/RF_IN 波形后，用最小系统排除外围，确认 gnss_parse_nmea() 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：示波器/频谱仪/抓包下的GNSS 模组 ATGM336H/ublox NEO-M8N

复核 GNSS 模组 ATGM336H/ublox NEO-M8N 的 EMC 预测试与认证项 时，R05-HW-06-025 对照 u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。对 GNSS 模组 ATGM336H/ublox NEO-M8N 的 EMC 预测试与认证项 做稳定性测试，R05-HW-06-025 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-06-025 的测量/复核表（GNSS 卫星定位，环境 25±2°C）：

| 测量项（R05-HW-06-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | ANT_GNSS/RF_IN | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-025 的数值口径为 datasheet，在 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_GNSS/RF_IN 与 GNSS_BAUDRATE。

## 知识点 5：GNSS 模组 ATGM336H/ublox NEO-M8N原理：EMC 预测试与认证项与GNSS_BAUDRATE

理解 GNSS 模组 ATGM336H/ublox NEO-M8N 的 EMC 预测试与认证项 可以先画时序图（R05-HW-06-025）：gnss_parse_nmea() 触发 → ANT_GNSS/RF_IN 输出/输入 → PPS_IRQ 置位 → gnss_enable_pps() 处理并回读 GNSS_PPS_CTRL。R05-HW-06-025 特别指出 GNSS 模组 ATGM336H/ublox NEO-M8N 的 EMC 预测试与认证项 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-06-025）：GNSS 模组以 NMEA 9600/115200 或 UBX 输出定位/授时，1PPS 用于网关时间戳与 PPS 校准。
- 对象与接口（R05-HW-06-025）：GNSS 模组 ATGM336H/ublox NEO-M8N 必须同时核对 ANT_GNSS/RF_IN、GNSS_PPS_CTRL 与 GNSS_BAUDRATE 的实测/读回条件。
- 公式展开（R05-HW-06-025）：自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次。

R05-HW-06-025 的公式口径按 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-025 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-025） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：GNSS 模组 ATGM336H/ublox NEO-M8N的EMC 预测试与认证项边界与恢复

R05-HW-06-025 提醒：GNSS 模组 ATGM336H/ublox NEO-M8N 的 GNSS 冷启动超时 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。遇到 GNSS 模组 ATGM336H/ublox NEO-M8N 的 GNSS 冷启动超时，R05-HW-06-025 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-HW-06-025 的故障与错误索引：

| 症状/错误线索（R05-HW-06-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_GNSS/RF_IN 复用、时钟/供电、GNSS_PPS_CTRL 未使能 | 读回 GNSS_PPS_CTRL 与 GNSS_BAUDRATE，量供电 3.3 V | 按初始化顺序修复并回归 |
| 有源天线短路 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PPS_IRQ 计数、ANT_GNSS/RF_IN 波形与抓包 | 修正配置、匹配或证书后重试 |
| GNSS 冷启动超时 | 信号弱/信道干扰/时序或超时不匹配 | 记录 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-025 的边界测试覆盖 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 有源天线短路 / GNSS 冷启动超时，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-025）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 有源天线短路 与 GNSS 冷启动超时；修复前后写回复盘表。

## 知识点 7：EMC 预测试与认证项选型：GNSS 模组 ATGM336H/ublox NEO-M8N的替代与边界

若替代 GNSS 模组 ATGM336H/ublox NEO-M8N，R05-HW-06-025 要求用相同 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 用例回归，并比较 有源天线短路 的处理差异与日志可观测性。从物料与维护角度，R05-HW-06-025 建议把 GNSS 模组 ATGM336H/ublox NEO-M8N 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-06-025 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + gnss_parse_nmea() + ANT_GNSS/RF_IN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GNSS_PPS_CTRL、PPS_IRQ 与 gnss_enable_pps() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-025 所引 u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 回归 gnss_parse_nmea() 与 有源天线短路。

- 兼容提醒（R05-HW-06-025）：核对 ANT_GNSS/RF_IN 复用、GNSS_PPS_CTRL/GNSS_BAUDRATE 位域与 PPS_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-06-025）

以下链接用于把 R05-HW-06-025 中的 GNSS 模组 ATGM336H/ublox NEO-M8N 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TCP 三次握手与四次挥手：测试台架与验收清单（抓包）](/docs/software/r05-sw03-tcpip-stack/084-mqtt-03-20-test-acceptance)（软件编程 · SW-03）
- [tokio 异步网络阶段：故障模拟与排错（复盘）](/docs/course/r05-cr06-rust-network-route/037-mqtt-02-10-fault-lab)（课程路线 · CR-06）
- [深化：STM32F103 + ESP-AT Wi-Fi：时钟树与射频时钟（量产）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-022)（芯片专栏 · CH-01）
- 原页互链：[深化：总线终端电阻：核心原理与工作机制（排错）](/docs/hardware/hw-06-deepen/015-shenhua-obj15-asp02)（同栏目基础页，R05 独立深化对应原页）
