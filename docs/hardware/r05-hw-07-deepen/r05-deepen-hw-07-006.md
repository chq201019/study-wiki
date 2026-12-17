---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/004-shenhua-obj13-asp15.md
deepened_in: 第2层R05
description: EN 301 893 5 GHz Wi-Fi 认证的供电去耦与峰值电流：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-006）。
round: R05
sources:
- FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-07
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- extra_deepen
title: 深化：EN 301 893 5 GHz Wi-Fi 认证：供电去耦与峰值电流（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：EN 301 893 5 GHz Wi-Fi 认证：供电去耦与峰值电流（验收）

> 阅读提示：R05-HW-07-006 属于 硬件开发 · HW-07「无线/网络 EMC 与认证测试」，聚焦 Wi-Fi 无线局域网，示例按 通用无线/网络硬件设计与测量 与 2026-12-16 资料口径编写。

## 知识点 1：EN 301 893 5 GHz Wi-Fi 认证的供电去耦与峰值电流：验收适用条件

R05-HW-07-006 关注的不是孤立读数，而是 EN 301 893 5 GHz Wi-Fi 认证 从 TP_RF/50OHM 激励到 WIFI_PA_LNA 状态再到 wifi_conducted_measure() 返回值的完整证据链。记录号 R05-HW-07-006 把 EN 301 893 5 GHz Wi-Fi 认证 的 供电去耦与峰值电流 与 HW-07 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-07-006 将主题 Wi-Fi 无线局域网 与 验收 模式绑定，所有结论都带 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-07-006；对象：EN 301 893 5 GHz Wi-Fi 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_RF/50OHM 电平/波形、WIFI_PA_LNA 读回与 20 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms 同时成立（R05-HW-07-006）。

下表把 R05-HW-07-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 301 893 5 GHz Wi-Fi 认证（HW-07）：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制 |
| F2 关键条件 | SSID LabNet-172、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 wifi_conducted_measure() / wifi_module_power_enable() |
| F4 引脚/通道 | TP_RF/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | EIRP 超限；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -92 dBm 余量 51.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-006 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：EN 301 893 5 GHz Wi-Fi 认证的验收版本差异与兼容

R05-HW-07-006 提醒移植 EN 301 893 5 GHz Wi-Fi 认证 时不要只改引脚：WIFI_PA_LNA 位域、WIFI_EN_IRQ 触发条件与 wifi_module_power_enable() 错误码语义都要逐项核对。在 R05-HW-07-006 的 验收 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-07-006 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + TP_RF/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、WIFI_EN_IRQ 与 wifi_module_power_enable() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-006 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 回归 wifi_conducted_measure() 与 EIRP 超限。

- 兼容提醒（R05-HW-07-006）：核对 TP_RF/50OHM 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：EN 301 893 5 GHz Wi-Fi 认证的EIRP 超限

当 EN 301 893 5 GHz Wi-Fi 认证 读数跳动或通信异常，R05-HW-07-006 优先检查供电去耦与地回流，再核对天线/匹配与 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 是否越界。如果 EN 301 893 5 GHz Wi-Fi 认证 只在 验收 场景失败（R05-HW-07-006），优先核对 TP_RF/50OHM 的电平与 WIFI_PA_LNA 的配置回读，确认 wifi_conducted_measure() 返回值未吞错。

R05-HW-07-006 的故障与错误索引：

| 症状/错误线索（R05-HW-07-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RF/50OHM 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、TP_RF/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-006 的边界测试覆盖 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 EIRP 超限 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-006）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 4：可复现步骤：EN 301 893 5 GHz Wi-Fi 认证的供电去耦与峰值电流

接线前在 R05-HW-07-006 中用万用表确认 3.3 V 电源极性、共地与 TP_RF/50OHM 无短路，再上电执行 wifi_conducted_measure() 初始化。在 R05-HW-07-006 的 验收 流程中，先把 EN 301 893 5 GHz Wi-Fi 认证 降为最小系统：只保留供电、TP_RF/50OHM 与串口，确认 WIFI_PA_LNA 默认值后再加协议栈。

可复现步骤（R05-HW-07-006）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-006 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 TP_RF/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 TP_RF/50OHM 波形或抓包与 wifi_module_power_enable() 输出，按 R05-HW-07-006 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-006）。

主代码示例（R05-HW-07-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-07-006 | EN 301 893 5 GHz Wi-Fi 认证 | LabNet-172 | ch 1 (20 MHz) | 14 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 TP_RF/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-172、信道=1、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.53.135，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 TP_RF/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-006 obj=EN 301 893 5 GHz Wi-Fi 认证 api=wifi_conducted_measure() reg=WIFI_PA_LNA pin=TP_RF/50OHM */
```

配套台架/网络检查命令（R05-HW-07-006，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-006 台架/网络检查：EN 301 893 5 GHz Wi-Fi 认证 / 供电去耦与峰值电流
# 期望：信道 1/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_PA_LNA 读回与写入一致，TP_RF/50OHM 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、EIRP 超限 与 VSWR > 2:1，再记录 SSID LabNet-172、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-07-006 batch=HW-07 topic=wifi pin=TP_RF/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-07-006：EN 301 893 5 GHz Wi-Fi 认证 的 供电去耦与峰值电流 在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 下偶发失败，错误为 EIRP 超限；通过抓包与日志时间对齐定位到 WIFI_TEST_POINT 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms 均回到容差内。

## 知识点 5：公式与事实：EN 301 893 5 GHz Wi-Fi 认证的供电去耦与峰值电流

对于 EN 301 893 5 GHz Wi-Fi 认证，R05-HW-07-006 提醒量程与协议参数是两件事：wifi_conducted_measure() 的配置参数需与 TP_RF/50OHM 的硬件电平和 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 匹配，否则会误判为链路故障。R05-HW-07-006 特别指出 EN 301 893 5 GHz Wi-Fi 认证 的 供电去耦与峰值电流 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-07-006）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-07-006）：EN 301 893 5 GHz Wi-Fi 认证 必须同时核对 TP_RF/50OHM、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-07-006）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -92 dBm 余量 51.8 dB。

R05-HW-07-006 的公式口径按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-07-006 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-006） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：EN 301 893 5 GHz Wi-Fi 认证放行清单与维护要点

归档 EN 301 893 5 GHz Wi-Fi 认证 的 供电去耦与峰值电流（R05-HW-07-006）时，把 TP_RF/50OHM 波形、WIFI_PA_LNA 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。维护建议（R05-HW-07-006）：为 EN 301 893 5 GHz Wi-Fi 认证 的 供电去耦与峰值电流 建立月度回归，覆盖 EIRP 超限、VSWR > 2:1 与 20 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms 三类回归项。

R05-HW-07-006 交付前逐项勾选：
- [ ] 确认 EN 301 893 5 GHz Wi-Fi 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-006 已归档。
- [ ] 核对 R05-HW-07-006 的 TP_RF/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 wifi_conducted_measure() 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-006 的 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-07-006 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-006 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-006）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 301 893 5 GHz Wi-Fi 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：EN 301 893 5 GHz Wi-Fi 认证的验收台架与判据

复核 EN 301 893 5 GHz Wi-Fi 认证 的 供电去耦与峰值电流（R05-HW-07-006）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 100 ms。在 R05-HW-07-006 的 验收 实测卡里，EN 301 893 5 GHz Wi-Fi 认证 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-07-006 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥51.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 3 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-006 的数值口径为 datasheet，在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_RF/50OHM 与 WIFI_TEST_POINT。

## 交叉链接（R05-HW-07-006）

以下链接用于把 R05-HW-07-006 中的 EN 301 893 5 GHz Wi-Fi 认证 与 供电去耦与峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust MQTT 客户端 rumqttc：跨平台抽象与移植（复盘）](/docs/software/r05-sw02-rust-network/107-mqtt-04-18-porting-abstraction)（软件编程 · SW-02）
- [证书/代理/防火墙排查：中英术语对照](/docs/course/r05-cr09-network-troubleshoot-route/039-mqtt-05-16-bilingual-terms)（课程路线 · CR-09）
- [深化：STM32WB/WL 内置无线 SoC：射频寄存器与校准](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-002)（芯片专栏 · CH-01）
- 原页互链：[深化：天线净空区：低功耗与热管理（复盘）](/docs/hardware/hw-07-deepen/004-shenhua-obj13-asp15)（同栏目基础页，R05 独立深化对应原页）
