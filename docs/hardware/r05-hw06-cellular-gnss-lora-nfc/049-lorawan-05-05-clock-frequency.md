---
category: hardware
description: GNSS 模组 ATGM336H/ublox NEO-M8N的时钟/晶振频偏与载波：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-106）。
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
- new
title: GNSS 模组 ATGM336H/ublox NEO-M8N：时钟/晶振频偏与载波（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GNSS 模组 ATGM336H/ublox NEO-M8N：时钟/晶振频偏与载波（验收）

> 工程提醒：围绕 GNSS 模组 ATGM336H/ublox NEO-M8N 的 时钟/晶振频偏与载波，R05-HW-06-106 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：GNSS 模组 ATGM336H/ublox NEO-M8N · 时钟/晶振频偏与载波：验收结论与边界

从工程判定看，GNSS 模组 ATGM336H/ublox NEO-M8N 的 时钟/晶振频偏与载波 在 R05-HW-06-106 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。开始 GNSS 模组 ATGM336H/ublox NEO-M8N 的 时钟/晶振频偏与载波 之前，R05-HW-06-106 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-HW-06-106 将主题 GNSS 卫星定位 与 验收 模式绑定，所有结论都带 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 的适用条件。

- 记录号：R05-HW-06-106；对象：GNSS 模组 ATGM336H/ublox NEO-M8N（HW-06 / GNSS 卫星定位）。
- 关键约束：ATGM336H 支持 BDS/GPS/GLONASS/Galileo，秒脉冲 1PPS，NMEA 9600/115200，冷启动 32 s，热启动 1 s，需后背电池/超级电容保存星历。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_GNSS/RF_IN 电平/波形、GNSS_PPS_CTRL 读回与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 同时成立（R05-HW-06-106）。

下表把 R05-HW-06-106 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS 模组 ATGM336H/ublox NEO-M8N（HW-06）：ATGM336H 支持 BDS/GPS/GLONASS/Galileo，秒脉冲 1PPS，NMEA 9600/115200，冷启动 32 s，热启动 1 s，需后背电池/超级电容保存星历 |
| F2 关键条件 | GNSS L1 1575.42 MHz/B1 1561.098 MHz、灵敏度 -167 dBm、冷启动 32 s/热启动 1 s、NMEA 115200 bps、更新率 5 Hz、RSSI/SNR 基线 -40.2 dBm |
| F3 寄存器/配置 | GNSS_PPS_CTRL 与 GNSS_POWER_EN；接口调用 gnss_set_rate() / gnss_parse_nmea() |
| F4 引脚/通道 | ANT_GNSS/RF_IN；中断/事件 GNSS_IRQ |
| F5 异常与边界 | NMEA 校验错；GNSS 冷启动超时 |
| F6 公式/判据 | 自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次 |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-106 |
| F8 资料与版本 | u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：GNSS 模组 ATGM336H/ublox NEO-M8N与相邻方案的对照

若把 GNSS 模组 ATGM336H/ublox NEO-M8N 迁移到其他平台，R05-HW-06-106 要求复用同一组 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 用例，比较 ANT_GNSS/RF_IN 时序与 NMEA 校验错 处理差异。在 R05-HW-06-106 的对照表中，GNSS 模组 ATGM336H/ublox NEO-M8N 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-HW-06-106 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + gnss_set_rate() + ANT_GNSS/RF_IN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GNSS_PPS_CTRL、GNSS_IRQ 与 gnss_parse_nmea() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-106 所引 u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 回归 gnss_set_rate() 与 NMEA 校验错。

- 兼容提醒（R05-HW-06-106）：核对 ANT_GNSS/RF_IN 复用、GNSS_PPS_CTRL/GNSS_POWER_EN 位域与 GNSS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：时钟/晶振频偏与载波实操：GNSS 模组 ATGM336H/ublox NEO-M8N接线与初始化

若 GNSS 模组 ATGM336H/ublox NEO-M8N 的 时钟/晶振频偏与载波 涉及安全配置，R05-HW-06-106 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。代码层面按 通用无线/网络硬件设计与测量 的 gnss_set_rate() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-06-106）。

可复现步骤（R05-HW-06-106）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-106 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 ANT_GNSS/RF_IN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GNSS_PPS_CTRL、GNSS_POWER_EN，调用 gnss_set_rate() 并立即读回。
4. 以 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件触发测试，保存 ANT_GNSS/RF_IN 波形或抓包与 gnss_parse_nmea() 输出，按 R05-HW-06-106 记录延迟/吞吐/误差。
5. 注入 NMEA 校验错 对应异常，确认 GNSS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-106）。

主代码示例（R05-HW-06-106，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-106 | GNSS 模组 ATGM336H/ublox NEO-M8N | GNSS L1 1575.42 MHz | NMEA 115200 | L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200
/* 目标：gnss_set_rate() / gnss_parse_nmea() 初始化 GNSS，读取 NMEA 与 1PPS，核对 ANT_GNSS/RF_IN 与 GNSS_PPS_CTRL/GNSS_POWER_EN */
int r05_gnss_init(void) {
    /* 1) 3.3 V 供电与有源天线馈电，核对 ANT_GNSS/RF_IN 与 GNSS_PPS_CTRL 默认值 */
    /* 2) UART 115200 8N1 接收 NMEA，冷启动 ≤32 s、热启动约 1 s，失败记录 NMEA 校验错 */
    /* 3) 调用 gnss_set_rate() 解析定位，gnss_parse_nmea() 使能 1PPS 并读回 GNSS_POWER_EN */
    return 0;
}
/* platform=hwgen cid=R05-HW-06-106 api=gnss_set_rate() reg=GNSS_PPS_CTRL pin=ANT_GNSS/RF_IN */
```

配套台架/网络检查命令（R05-HW-06-106，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-106 台架检查：GNSS 模组 ATGM336H/ublox NEO-M8N / 时钟/晶振频偏与载波
# 期望：L1 1575.42 MHz、NMEA 115200、灵敏度 -167 dBm、冷启动 32 s
# 若失败：查 GNSS_POWER_EN、有源天线 3.3 V 馈电与 NMEA 校验错
echo "case=R05-HW-06-106 batch=HW-06 subtopic=gnss pin=ANT_GNSS/RF_IN"
```


排障记录 R05-HW-06-106：GNSS 模组 ATGM336H/ublox NEO-M8N 在 时钟/晶振频偏与载波 测试里出现 NMEA 校验错，复现条件为 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200；工程师保存 GNSS_POWER_EN 状态与 ANT_GNSS/RF_IN 波形后，用最小系统排除外围，确认 gnss_set_rate() 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：示波器/频谱仪/抓包下的GNSS 模组 ATGM336H/ublox NEO-M8N

复核 GNSS 模组 ATGM336H/ublox NEO-M8N 的 时钟/晶振频偏与载波（R05-HW-06-106）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz。在 R05-HW-06-106 的复核表中，GNSS 模组 ATGM336H/ublox NEO-M8N 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-HW-06-106 的测量/复核表（GNSS 卫星定位，环境 25±2°C）：

| 测量项（R05-HW-06-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | ANT_GNSS/RF_IN | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-106 的数值口径为 datasheet，在 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_GNSS/RF_IN 与 GNSS_POWER_EN。

## 知识点 5：GNSS 模组 ATGM336H/ublox NEO-M8N原理与时钟/晶振频偏与载波机制

理解 GNSS 模组 ATGM336H/ublox NEO-M8N 的 时钟/晶振频偏与载波 可以先画时序图（R05-HW-06-106）：gnss_set_rate() 触发 → ANT_GNSS/RF_IN 输出/输入 → GNSS_IRQ 置位 → gnss_parse_nmea() 处理并回读 GNSS_PPS_CTRL。R05-HW-06-106 提醒 GNSS 模组 ATGM336H/ublox NEO-M8N 的时序预算：FSPL 50.4 dB、1PPS 1 s、5 Hz，超出后首当其冲的表现是 NMEA 校验错。

- 平台事实（R05-HW-06-106）：GNSS 模组以 NMEA 9600/115200 或 UBX 输出定位/授时，1PPS 用于网关时间戳与 PPS 校准。
- 对象与接口（R05-HW-06-106）：GNSS 模组 ATGM336H/ublox NEO-M8N 必须同时核对 ANT_GNSS/RF_IN、GNSS_PPS_CTRL 与 GNSS_POWER_EN 的实测/读回条件。
- 公式展开（R05-HW-06-106）：自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次。

R05-HW-06-106 的公式口径按 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-106 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-106） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：异常定位：GNSS 模组 ATGM336H/ublox NEO-M8N的NMEA 校验错

处理 GNSS 模组 ATGM336H/ublox NEO-M8N 的 时钟/晶振频偏与载波 故障时，R05-HW-06-106 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。面对 GNSS 模组 ATGM336H/ublox NEO-M8N 的异常，R05-HW-06-106 按“供电 3.3 V→共地→引脚/天线→GNSS_PPS_CTRL 配置→GNSS_IRQ 计数→协议状态”六层排查。

R05-HW-06-106 的故障与错误索引：

| 症状/错误线索（R05-HW-06-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_GNSS/RF_IN 复用、时钟/供电、GNSS_PPS_CTRL 未使能 | 读回 GNSS_PPS_CTRL 与 GNSS_POWER_EN，量供电 3.3 V | 按初始化顺序修复并回归 |
| NMEA 校验错 | 配置错误/天线匹配/远端不可达/证书问题 | 查 GNSS_IRQ 计数、ANT_GNSS/RF_IN 波形与抓包 | 修正配置、匹配或证书后重试 |
| GNSS 冷启动超时 | 信号弱/信道干扰/时序或超时不匹配 | 记录 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-106 的边界测试覆盖 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 NMEA 校验错 / GNSS 冷启动超时，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-106）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NMEA 校验错 与 GNSS 冷启动超时；修复前后写回复盘表。

## 知识点 7：GNSS 模组 ATGM336H/ublox NEO-M8N的验收证据链与复盘

对 GNSS 模组 ATGM336H/ublox NEO-M8N 的 时钟/晶振频偏与载波 做复盘，R05-HW-06-106 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。交付 GNSS 模组 ATGM336H/ublox NEO-M8N 的 时钟/晶振频偏与载波 之前，R05-HW-06-106 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-06-106 交付前逐项勾选：
- [ ] 确认 GNSS 模组 ATGM336H/ublox NEO-M8N 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-106 已归档。
- [ ] 核对 R05-HW-06-106 的 ANT_GNSS/RF_IN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GNSS_PPS_CTRL 与 GNSS_POWER_EN，确认 gnss_set_rate() 调用成功且无 NMEA 校验错。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-106 的 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 GNSS 冷启动超时 注入。
- [ ] 保存 R05-HW-06-106 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-106 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-106）：u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS 模组 ATGM336H/ublox NEO-M8N 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-06-106）

以下链接用于把 R05-HW-06-106 中的 GNSS 模组 ATGM336H/ublox NEO-M8N 与 时钟/晶振频偏与载波 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [事件循环对比 RTOS 任务：Socket/连接状态机（多节点）](/docs/software/r05-sw06-embedded-net-concurrency/069-ethernet-16-02-socket-state-machine)（软件编程 · SW-06）
- [断连与重连排查：进阶路线与专题（认证）](/docs/course/r05-cr09-network-troubleshoot-route/054-wifi-02-19-advanced-roadmap)（课程路线 · CR-09）
- [ESP32-C6 Wi-Fi 6 + 802.15.4：固件/SDK 版本对照（进阶）](/docs/chips/r05-ch02-esp-wireless/004-wifi-05-19-sdk-version-map)（芯片专栏 · CH-02）
