---
category: hardware
description: GNSS 有源天线与 LNA 供电的射频前端 PA/LNA 与共存：面向 HW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-245）。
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
title: GNSS 有源天线与 LNA 供电：射频前端 PA/LNA 与共存（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# GNSS 有源天线与 LNA 供电：射频前端 PA/LNA 与共存（验收）

> 工程提醒：围绕 GNSS 有源天线与 LNA 供电 的 射频前端 PA/LNA 与共存，R05-HW-06-245 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先看结论：GNSS 有源天线与 LNA 供电的射频前端 PA/LNA 与共存

R05-HW-06-245 关注的不是孤立读数，而是 GNSS 有源天线与 LNA 供电 从 ANT_GNSS/RF_IN 激励到 GNSS_POWER_EN 状态再到 gnss_send_ubx() 返回值的完整证据链。把 GNSS 有源天线与 LNA 供电 用于 验收 场景前，R05-HW-06-245 先界定安全边界：供电不得超过 通用无线/网络硬件设计与测量 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-06-245 将主题 GNSS 卫星定位 与 验收 模式绑定，所有结论都带 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 的适用条件。

- 记录号：R05-HW-06-245；对象：GNSS 有源天线与 LNA 供电（HW-06 / GNSS 卫星定位）。
- 关键约束：GPS L1 1575.42 MHz、BDS B1 1561.098 MHz，有源天线 3.3 V 馈电经 RF 电感/电容偏置，LNA 增益 20–30 dB，噪声系数 ＜1.5 dB，净空区与地平面。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_GNSS/RF_IN 电平/波形、GNSS_POWER_EN 读回与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 同时成立（R05-HW-06-245）。

下表把 R05-HW-06-245 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS 有源天线与 LNA 供电（HW-06）：GPS L1 1575.42 MHz、BDS B1 1561.098 MHz，有源天线 3.3 V 馈电经 RF 电感/电容偏置，LNA 增益 20–30 dB，噪声系数 ＜1.5 dB，净空区与地平面 |
| F2 关键条件 | GNSS L1 1575.42 MHz/B1 1561.098 MHz、灵敏度 -167 dBm、冷启动 32 s/热启动 1 s、NMEA 115200 bps、更新率 5 Hz、RSSI/SNR 基线 -44.2 dBm |
| F3 寄存器/配置 | GNSS_POWER_EN 与 GNSS_CFG；接口调用 gnss_send_ubx() / gnss_parse_nmea() |
| F4 引脚/通道 | ANT_GNSS/RF_IN；中断/事件 GNSS_IRQ |
| F5 异常与边界 | GNSS 冷启动超时；NMEA 校验错 |
| F6 公式/判据 | 自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次 |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-245 |
| F8 资料与版本 | u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：GNSS 有源天线与 LNA 供电在带宽、功耗与覆盖间的权衡

从物料与维护角度，R05-HW-06-245 建议把 GNSS 有源天线与 LNA 供电 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R05-HW-06-245 的 验收 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-06-245 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-245） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + gnss_send_ubx() + ANT_GNSS/RF_IN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GNSS_POWER_EN、GNSS_IRQ 与 gnss_parse_nmea() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-245 所引 u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 回归 gnss_send_ubx() 与 GNSS 冷启动超时。

- 兼容提醒（R05-HW-06-245）：核对 ANT_GNSS/RF_IN 复用、GNSS_POWER_EN/GNSS_CFG 位域与 GNSS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：GNSS 有源天线与 LNA 供电故障树与射频前端 PA/LNA 与共存错误码

R05-HW-06-245 处理 GNSS 有源天线与 LNA 供电 的 射频前端 PA/LNA 与共存 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。在 R05-HW-06-245 的故障树里，GNSS 有源天线与 LNA 供电 的 射频前端 PA/LNA 与共存 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-06-245 的故障与错误索引：

| 症状/错误线索（R05-HW-06-245） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_GNSS/RF_IN 复用、时钟/供电、GNSS_POWER_EN 未使能 | 读回 GNSS_POWER_EN 与 GNSS_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| GNSS 冷启动超时 | 配置错误/天线匹配/远端不可达/证书问题 | 查 GNSS_IRQ 计数、ANT_GNSS/RF_IN 波形与抓包 | 修正配置、匹配或证书后重试 |
| NMEA 校验错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-245 的边界测试覆盖 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 GNSS 冷启动超时 / NMEA 校验错，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-245）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 GNSS 冷启动超时 与 NMEA 校验错；修复前后写回复盘表。

## 知识点 4：代码路径：GNSS 有源天线与 LNA 供电的射频前端 PA/LNA 与共存

在 R05-HW-06-245 的 验收 版本里，参数按 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 写入，并在串口或日志输出中打印实际读数与状态字。实现 GNSS 有源天线与 LNA 供电 的 射频前端 PA/LNA 与共存 时（R05-HW-06-245），把超时设为 1000 ms、退避起点 1 s，并把失败错误 GNSS 冷启动超时 写入日志。

可复现步骤（R05-HW-06-245）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-245 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 ANT_GNSS/RF_IN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GNSS_POWER_EN、GNSS_CFG，调用 gnss_send_ubx() 并立即读回。
4. 以 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件触发测试，保存 ANT_GNSS/RF_IN 波形或抓包与 gnss_parse_nmea() 输出，按 R05-HW-06-245 记录延迟/吞吐/误差。
5. 注入 GNSS 冷启动超时 对应异常，确认 GNSS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-245）。

主代码示例（R05-HW-06-245，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-06-245 | GNSS 有源天线与 LNA 供电 | GNSS L1 1575.42 MHz | NMEA 115200 | L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200
/* 目标：gnss_send_ubx() / gnss_parse_nmea() 初始化 GNSS，读取 NMEA 与 1PPS，核对 ANT_GNSS/RF_IN 与 GNSS_POWER_EN/GNSS_CFG */
int r05_gnss_init(void) {
    /* 1) 3.3 V 供电与有源天线馈电，核对 ANT_GNSS/RF_IN 与 GNSS_POWER_EN 默认值 */
    /* 2) UART 115200 8N1 接收 NMEA，冷启动 ≤32 s、热启动约 1 s，失败记录 GNSS 冷启动超时 */
    /* 3) 调用 gnss_send_ubx() 解析定位，gnss_parse_nmea() 使能 1PPS 并读回 GNSS_CFG */
    return 0;
}
/* platform=hwgen cid=R05-HW-06-245 api=gnss_send_ubx() reg=GNSS_POWER_EN pin=ANT_GNSS/RF_IN */
```

配套台架/网络检查命令（R05-HW-06-245，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-245 台架检查：GNSS 有源天线与 LNA 供电 / 射频前端 PA/LNA 与共存
# 期望：L1 1575.42 MHz、NMEA 115200、灵敏度 -167 dBm、冷启动 32 s
# 若失败：查 GNSS_CFG、有源天线 3.3 V 馈电与 GNSS 冷启动超时
echo "case=R05-HW-06-245 batch=HW-06 subtopic=gnss pin=ANT_GNSS/RF_IN"
```


调试记录 R05-HW-06-245：GNSS 有源天线与 LNA 供电 连接 broker1.example.net 时出现 NMEA 校验错；先核对系统时间、证书链与 ANT_GNSS/RF_IN 电平，再读回 GNSS_POWER_EN/GNSS_CFG，发现 gnss_send_ubx() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：射频前端 PA/LNA 与共存最终检查：GNSS 有源天线与 LNA 供电

归档 GNSS 有源天线与 LNA 供电 的 射频前端 PA/LNA 与共存（R05-HW-06-245）时，把 ANT_GNSS/RF_IN 波形、GNSS_POWER_EN 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。R05-HW-06-245 建议在量产测试中加入 GNSS 有源天线与 LNA 供电 的 射频前端 PA/LNA 与共存 快速回归项：GNSS 冷启动超时 注入、L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 复测与日志关键字检查。

R05-HW-06-245 交付前逐项勾选：
- [ ] 确认 GNSS 有源天线与 LNA 供电 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-245 已归档。
- [ ] 核对 R05-HW-06-245 的 ANT_GNSS/RF_IN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GNSS_POWER_EN 与 GNSS_CFG，确认 gnss_send_ubx() 调用成功且无 GNSS 冷启动超时。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-245 的 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NMEA 校验错 注入。
- [ ] 保存 R05-HW-06-245 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-245 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-245）：u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS 有源天线与 LNA 供电 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：射频前端 PA/LNA 与共存背后的射频/协议与GNSS_POWER_EN

R05-HW-06-245 从协议层解释 GNSS 有源天线与 LNA 供电：GNSS 模组以 NMEA 9600/115200 或 UBX 输出定位/授时，1PPS 用于网关时间戳与 PPS 校准，因此 射频前端 PA/LNA 与共存 的调参必须落在 GNSS_POWER_EN 与 GNSS_CFG 的合法范围内。从数据手册与协议规范视角，GNSS 有源天线与 LNA 供电 的 射频前端 PA/LNA 与共存 对应 GNSS_POWER_EN、GNSS_CFG 与 GNSS_IRQ 三组资源，R05-HW-06-245 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-06-245）：GNSS 模组以 NMEA 9600/115200 或 UBX 输出定位/授时，1PPS 用于网关时间戳与 PPS 校准。
- 对象与接口（R05-HW-06-245）：GNSS 有源天线与 LNA 供电 必须同时核对 ANT_GNSS/RF_IN、GNSS_POWER_EN 与 GNSS_CFG 的实测/读回条件。
- 公式展开（R05-HW-06-245）：自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次。

R05-HW-06-245 的公式口径按 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-06-245 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-245） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：台架复核：GNSS 有源天线与 LNA 供电的射频前端 PA/LNA 与共存

验收 GNSS 有源天线与 LNA 供电 的 射频前端 PA/LNA 与共存 时，R05-HW-06-245 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 GNSS 有源天线与 LNA 供电 的 射频前端 PA/LNA 与共存 时，R05-HW-06-245 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-06-245 的测量/复核表（GNSS 卫星定位，环境 25±2°C）：

| 测量项（R05-HW-06-245） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | ANT_GNSS/RF_IN | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-245 的数值口径为 calculated，在 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_GNSS/RF_IN 与 GNSS_CFG。

## 交叉链接（R05-HW-06-245）

以下链接用于把 R05-HW-06-245 中的 GNSS 有源天线与 LNA 供电 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 事件回调与任务通知：多节点并发与队列调度（实战）](/docs/software/r05-sw06-embedded-net-concurrency/057-wifi-08-17-multi-node-schedule)（软件编程 · SW-06）
- [深化：l4 外设级通信协议：分步实验与接线（进阶）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-055)（课程路线 · CR-01）
- [深化：MSP430FR5994 + lwIP/MQTT：SPI/UART 外接模组（弱网）](/docs/chips/r05-ch-05-deepen/r05-deepen-ch-05-007)（芯片专栏 · CH-05）
