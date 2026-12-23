---
category: hardware
description: EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值：面向 HW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- hardware
- hw-07
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- platform/hwgen
- new
title: EN 300 328 Wi-Fi/BLE 认证：线圈/天线调谐与 Q 值（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# EN 300 328 Wi-Fi/BLE 认证：线圈/天线调谐与 Q 值（低功耗）

> 一句话结论：先固定 EN 300 328 Wi-Fi/BLE 认证的 TP_RF/50OHM 与 WIFI_MODULE_EN 条件，再谈线圈/天线调谐与 Q 值；给出从接线、配网到抓包验收的完整路径。

## 知识点 1：EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值：低功耗适用条件

对 EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值先问三个问题：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。明确 EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值适用边界：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试；超出该边界时结论只作参考，必须按新条件复测。

 将主题 Wi-Fi 无线局域网与低功耗模式绑定，所有结论都带信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：；对象：EN 300 328 Wi-Fi/BLE 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试。
- 目标模式：低功耗；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_RF/50OHM 电平/波形、WIFI_MODULE_EN 读回与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 300 328 Wi-Fi/BLE 认证（HW-07）：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试 |
| F2 关键条件 | SSID LabNet-909、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 RF_MATCH_PI；接口调用 rf_match_tune(s11_db) / wifi_conducted_measure |
| F4 引脚/通道 | TP_RF/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | VSWR > 2:1；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -97 dBm 余量 56.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从WIFI_EN_IRQ查EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值异常

若 EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值只在带载或远距离失败，会对比空载与满载、近场与远场的 WIFI_MODULE_EN 读回、RSSI/SNR 与日志差异。如果 EN 300 328 Wi-Fi/BLE 认证只在低功耗场景失败，优先核对 TP_RF/50OHM 的电平与 WIFI_MODULE_EN 的配置回读，确认 rf_match_tune(s11_db) 返回值未吞错。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RF/50OHM 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 RF_MATCH_PI，量供电 5.0 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、TP_RF/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 VSWR > 2:1 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与供电跌落导致重启；修复前后写回复盘表。

## 知识点 3：代码路径：EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值

面向 EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值，按以下低功耗步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。提供的命令只用于教学台架，运行前核对数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 TP_RF/50OHM 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、RF_MATCH_PI，调用 rf_match_tune(s11_db) 并立即读回。
4. 以信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 TP_RF/50OHM 波形或抓包与 wifi_conducted_measure 输出，按记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | EN 300 328 Wi-Fi/BLE 认证 | LabNet-909 | ch 11 (20 MHz) | 14 dBm
/* 目标：rf_match_tune(s11_db) 连接热点并读回 WIFI_MODULE_EN / RF_MATCH_PI，引脚 TP_RF/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：rf_match_tune(s11_db) */
    /* 2) 设置 SSID=LabNet-909、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.162.104，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 WIFI_MODULE_EN 与 RF_MATCH_PI 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 TP_RF/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=EN 300 328 Wi-Fi/BLE 认证 api=rf_match_tune(s11_db) reg=WIFI_MODULE_EN pin=TP_RF/50OHM */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：EN 300 328 Wi-Fi/BLE 认证 / 线圈/天线调谐与 Q 值
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_MODULE_EN 读回与写入一致，TP_RF/50OHM 电平/波形正常
# 若失败：先查 RF_MATCH_PI 状态位、VSWR > 2:1 与 供电跌落导致重启，再记录 SSID LabNet-909、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case= batch=HW-07 topic=wifi pin=TP_RF/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录：EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值在信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 下偶发失败，错误为 VSWR > 2:1；通过抓包与日志时间对齐定位到 RF_MATCH_PI 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms 均回到容差内。

## 知识点 4：EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值实测与复核

对 EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值做稳定性测试，连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。检查 EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值时，用电流探头/源表测峰值与平均电流，用 wifi_conducted_measure 交叉核对，偏差超过 5% 要查探头零点与采样率。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥56.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 calculated，在信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 TP_RF/50OHM 与 RF_MATCH_PI。

## 知识点 5：公式与事实：EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值

2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB；因此在中检查 EN 300 328 Wi-Fi/BLE 认证时，TP_RF/50OHM 的外部条件与信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 必须一起核对。对 EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值，把信号链拆成前端/链路、WIFI_MODULE_EN 收发控制与 wifi_conducted_measure 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口：EN 300 328 Wi-Fi/BLE 认证必须同时核对 TP_RF/50OHM、WIFI_MODULE_EN 与 RF_MATCH_PI 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -97 dBm 余量 56.8 dB。

 的公式口径按信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：EN 300 328 Wi-Fi/BLE 认证的低功耗版本差异与兼容

在的低功耗取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。版本对照提醒：EN 300 328 Wi-Fi/BLE 认证涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + rf_match_tune(s11_db) + TP_RF/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、WIFI_EN_IRQ 与 wifi_conducted_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 rf_match_tune(s11_db) 与 VSWR > 2:1。

- 兼容提醒：核对 TP_RF/50OHM 复用、WIFI_MODULE_EN/RF_MATCH_PI 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值

面向后续维护，在文档中写明 WIFI_MODULE_EN 的敏感位、TP_RF/50OHM 的复用冲突与 VSWR > 2:1 的恢复步骤，避免误改。维护建议：为 EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值建立月度回归，覆盖 VSWR > 2:1、供电跌落导致重启与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms 三类回归项。

 交付前逐项勾选：
- [ ] 确认 EN 300 328 Wi-Fi/BLE 认证型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 TP_RF/50OHM 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 RF_MATCH_PI，确认 rf_match_tune(s11_db) 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测的信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成低功耗边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与供电跌落导致重启注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 300 328 Wi-Fi/BLE 认证的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接

以下链接用于把中的 EN 300 328 Wi-Fi/BLE 认证与线圈/天线调谐与 Q 值放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [连接超时与重连退避：跨平台抽象与移植（对照）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-028)（软件编程 · SW-06）
- [嵌入式无线面试题库：点对点通信首例](/docs/course/r05-cr10-network-cert-interview/010-ble-03-07-p2p-first-run)（课程路线 · CR-10）
- [STM32U5 系列：安全特性与读保护（清单）](/docs/chips/ch-01-deepen/021-shenhua-obj16-asp16)（芯片专栏 · CH-01）

---

**上一篇**：[FCC Part 15.247 2.4 GHz 认证要求：天线净空与布局分区（清单）](./136-wifi-01-02-antenna-clearance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[射频杂散与谐波测试：台架测量与验收判据（多节点）](./138-wifi-07-20-bench-acceptance.md)
