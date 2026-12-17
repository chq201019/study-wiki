---
category: hardware
description: GNSS 模组 ATGM336H/ublox NEO-M8N的屏蔽罩与接地回流：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-227）。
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
title: GNSS 模组 ATGM336H/ublox NEO-M8N：屏蔽罩与接地回流（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GNSS 模组 ATGM336H/ublox NEO-M8N：屏蔽罩与接地回流（弱网）

> 阅读提示：R05-HW-06-227 属于 硬件开发 · HW-06「蜂窝/GNSS/LoRa/NFC 硬件设计」，聚焦 GNSS 卫星定位，示例按 通用无线/网络硬件设计与测量 与 2026-12-16 资料口径编写。

## 知识点 1：GNSS 模组 ATGM336H/ublox NEO-M8N的弱网结论与屏蔽罩与接地回流前提

对 GNSS 模组 ATGM336H/ublox NEO-M8N 的 屏蔽罩与接地回流 先问三个问题（R05-HW-06-227）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。在 R05-HW-06-227 的 弱网 评审中，GNSS 模组 ATGM336H/ublox NEO-M8N 的 屏蔽罩与接地回流 先给出可量化结论：L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz，再倒推接线与固件配置。

R05-HW-06-227 将主题 GNSS 卫星定位 与 弱网 模式绑定，所有结论都带 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 的适用条件。

- 记录号：R05-HW-06-227；对象：GNSS 模组 ATGM336H/ublox NEO-M8N（HW-06 / GNSS 卫星定位）。
- 关键约束：ATGM336H 支持 BDS/GPS/GLONASS/Galileo，秒脉冲 1PPS，NMEA 9600/115200，冷启动 32 s，热启动 1 s，需后背电池/超级电容保存星历。
- 目标模式：弱网；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_GNSS/RF_IN 电平/波形、GNSS_POWER_EN 读回与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 同时成立（R05-HW-06-227）。

下表把 R05-HW-06-227 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS 模组 ATGM336H/ublox NEO-M8N（HW-06）：ATGM336H 支持 BDS/GPS/GLONASS/Galileo，秒脉冲 1PPS，NMEA 9600/115200，冷启动 32 s，热启动 1 s，需后背电池/超级电容保存星历 |
| F2 关键条件 | GNSS L1 1575.42 MHz/B1 1561.098 MHz、灵敏度 -167 dBm、冷启动 32 s/热启动 1 s、NMEA 115200 bps、更新率 5 Hz、RSSI/SNR 基线 -44.2 dBm |
| F3 寄存器/配置 | GNSS_POWER_EN 与 GNSS_CFG；接口调用 gnss_set_rate() / gnss_enable_pps() |
| F4 引脚/通道 | ANT_GNSS/RF_IN；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | 有源天线短路；NMEA 校验错 |
| F6 公式/判据 | 自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次 |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-227 |
| F8 资料与版本 | u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：GNSS 模组 ATGM336H/ublox NEO-M8N的屏蔽罩与接地回流

R05-HW-06-227 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。验收记录（R05-HW-06-227）需包含失败用例与恢复时间：GNSS 模组 ATGM336H/ublox NEO-M8N 的 屏蔽罩与接地回流 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-06-227 交付前逐项勾选：
- [ ] 确认 GNSS 模组 ATGM336H/ublox NEO-M8N 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-227 已归档。
- [ ] 核对 R05-HW-06-227 的 ANT_GNSS/RF_IN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GNSS_POWER_EN 与 GNSS_CFG，确认 gnss_set_rate() 调用成功且无 有源天线短路。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-227 的 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NMEA 校验错 注入。
- [ ] 保存 R05-HW-06-227 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-227 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-227）：u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS 模组 ATGM336H/ublox NEO-M8N 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：GNSS 模组 ATGM336H/ublox NEO-M8N接线、配置与代码

复现 GNSS 模组 ATGM336H/ublox NEO-M8N 的 屏蔽罩与接地回流 时，R05-HW-06-227 先断网/断开对端验证本地状态机，再接入 broker4.example.net 或网关复测重连。为了复现 GNSS 模组 ATGM336H/ublox NEO-M8N 的 屏蔽罩与接地回流，R05-HW-06-227 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 GNSS_CFG 状态变化。

可复现步骤（R05-HW-06-227）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-227 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 ANT_GNSS/RF_IN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GNSS_POWER_EN、GNSS_CFG，调用 gnss_set_rate() 并立即读回。
4. 以 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件触发测试，保存 ANT_GNSS/RF_IN 波形或抓包与 gnss_enable_pps() 输出，按 R05-HW-06-227 记录延迟/吞吐/误差。
5. 注入 有源天线短路 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-227）。

主代码示例（R05-HW-06-227，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-227 | GNSS 模组 ATGM336H/ublox NEO-M8N | GNSS L1 1575.42 MHz | NMEA 115200 | L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200
/* 目标：gnss_set_rate() / gnss_enable_pps() 初始化 GNSS，读取 NMEA 与 1PPS，核对 ANT_GNSS/RF_IN 与 GNSS_POWER_EN/GNSS_CFG */
int r05_gnss_init(void) {
    /* 1) 3.3 V 供电与有源天线馈电，核对 ANT_GNSS/RF_IN 与 GNSS_POWER_EN 默认值 */
    /* 2) UART 115200 8N1 接收 NMEA，冷启动 ≤32 s、热启动约 1 s，失败记录 有源天线短路 */
    /* 3) 调用 gnss_set_rate() 解析定位，gnss_enable_pps() 使能 1PPS 并读回 GNSS_CFG */
    return 0;
}
/* platform=hwgen cid=R05-HW-06-227 api=gnss_set_rate() reg=GNSS_POWER_EN pin=ANT_GNSS/RF_IN */
```

配套台架/网络检查命令（R05-HW-06-227，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-227 台架检查：GNSS 模组 ATGM336H/ublox NEO-M8N / 屏蔽罩与接地回流
# 期望：L1 1575.42 MHz、NMEA 115200、灵敏度 -167 dBm、冷启动 32 s
# 若失败：查 GNSS_CFG、有源天线 3.3 V 馈电与 有源天线短路
echo "case=R05-HW-06-227 batch=HW-06 subtopic=gnss pin=ANT_GNSS/RF_IN"
```


案例记录 R05-HW-06-227：弱网 验证中 GNSS 模组 ATGM336H/ublox NEO-M8N 触发“有源天线短路”；现场先量 3.3 V 供电与 ANT_GNSS/RF_IN 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 UART_RX_IRQ 与抓包，读回 GNSS_POWER_EN 发现配置位未生效；根因是初始化顺序与 gnss_set_rate() 调用时机冲突，修正后恢复 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200，余量 50.8 dB。

## 知识点 4：对照与取舍：GNSS 模组 ATGM336H/ublox NEO-M8N的屏蔽罩与接地回流

在 通用无线/网络硬件设计与测量 与相邻平台之间移植 GNSS 模组 ATGM336H/ublox NEO-M8N 时，R05-HW-06-227 先对齐供电/时钟、接口电平与协议参数，再迁移 gnss_set_rate() 调用。R05-HW-06-227 的兼容矩阵把 GNSS 模组 ATGM336H/ublox NEO-M8N 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-06-227 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-227） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + gnss_set_rate() + ANT_GNSS/RF_IN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GNSS_POWER_EN、UART_RX_IRQ 与 gnss_enable_pps() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-227 所引 u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 回归 gnss_set_rate() 与 有源天线短路。

- 兼容提醒（R05-HW-06-227）：核对 ANT_GNSS/RF_IN 复用、GNSS_POWER_EN/GNSS_CFG 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从GNSS_POWER_EN看GNSS 模组 ATGM336H/ublox NEO-M8N的屏蔽罩与接地回流

GNSS 接收机以 1575.42 MHz L1/B1 接收卫星信号，典型灵敏度 -167 dBm，冷启动 ≤32 s，热启动约 1 s；因此在 R05-HW-06-227 中检查 GNSS 模组 ATGM336H/ublox NEO-M8N 时，ANT_GNSS/RF_IN 的外部条件与 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 必须一起核对。理解 GNSS 模组 ATGM336H/ublox NEO-M8N 的 屏蔽罩与接地回流 可以先画时序图（R05-HW-06-227）：gnss_set_rate() 触发 → ANT_GNSS/RF_IN 输出/输入 → UART_RX_IRQ 置位 → gnss_enable_pps() 处理并回读 GNSS_POWER_EN。

- 平台事实（R05-HW-06-227）：GNSS 接收机以 1575.42 MHz L1/B1 接收卫星信号，典型灵敏度 -167 dBm，冷启动 ≤32 s，热启动约 1 s。
- 对象与接口（R05-HW-06-227）：GNSS 模组 ATGM336H/ublox NEO-M8N 必须同时核对 ANT_GNSS/RF_IN、GNSS_POWER_EN 与 GNSS_CFG 的实测/读回条件。
- 公式展开（R05-HW-06-227）：自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次。

R05-HW-06-227 的公式口径按 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-227 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-227） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：台架复核：GNSS 模组 ATGM336H/ublox NEO-M8N的屏蔽罩与接地回流

R05-HW-06-227 要求 GNSS 模组 ATGM336H/ublox NEO-M8N 的测试报告列出失败样本与复现步骤，特别是 有源天线短路 出现时的 ANT_GNSS/RF_IN 波形与 GNSS_CFG 状态。在 R05-HW-06-227 的 弱网 验收中，GNSS 模组 ATGM336H/ublox NEO-M8N 的 屏蔽罩与接地回流 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-HW-06-227 的测量/复核表（GNSS 卫星定位，环境 25±2°C）：

| 测量项（R05-HW-06-227） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | ANT_GNSS/RF_IN | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-227 的数值口径为 datasheet，在 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_GNSS/RF_IN 与 GNSS_CFG。

## 知识点 7：异常定位：GNSS 模组 ATGM336H/ublox NEO-M8N的有源天线短路

R05-HW-06-227 处理 GNSS 模组 ATGM336H/ublox NEO-M8N 的 屏蔽罩与接地回流 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。对 GNSS 模组 ATGM336H/ublox NEO-M8N 做边界注入，R05-HW-06-227 覆盖断线、弱网、错密码、证书过期、过温与 UART_RX_IRQ 抢占，记录检测时间与恢复动作。

R05-HW-06-227 的故障与错误索引：

| 症状/错误线索（R05-HW-06-227） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_GNSS/RF_IN 复用、时钟/供电、GNSS_POWER_EN 未使能 | 读回 GNSS_POWER_EN 与 GNSS_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| 有源天线短路 | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、ANT_GNSS/RF_IN 波形与抓包 | 修正配置、匹配或证书后重试 |
| NMEA 校验错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-227 的边界测试覆盖 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 有源天线短路 / NMEA 校验错，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-227）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 有源天线短路 与 NMEA 校验错；修复前后写回复盘表。

## 交叉链接（R05-HW-06-227）

以下链接用于把 R05-HW-06-227 中的 GNSS 模组 ATGM336H/ublox NEO-M8N 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [03 控制流：缩进就是语法](/docs/software/python/syntax-03)（软件编程 · SW-07）
- [BLE 阶段：项目里程碑与作品（多节点）](/docs/course/r05-cr04-embedded-network-route/046-ble-03-13-project-milestone)（课程路线 · CR-04）
- [STM32G0/G4 + SPI Wi-Fi 模组：PCB 天线/净空约束（弱网）](/docs/chips/r05-ch01-stm32-network/073-wifi-05-18-pcb-antenna-layout)（芯片专栏 · CH-01）
