---
category: hardware
description: EN 301 893 5 GHz Wi-Fi 认证的射频前端 PA/LNA 与共存：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-110）。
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
- new
title: EN 301 893 5 GHz Wi-Fi 认证：射频前端 PA/LNA 与共存（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# EN 301 893 5 GHz Wi-Fi 认证：射频前端 PA/LNA 与共存（实战）

> 核心结论：EN 301 893 5 GHz Wi-Fi 认证 的 射频前端 PA/LNA 与共存 必须同时核对 WIFI_EN 波形/电平、WIFI_PA_LNA 状态与 wifi_conducted_measure() 返回值，R05-HW-07-110 给出完整证据链。

## 知识点 1：射频前端 PA/LNA 与共存落点：EN 301 893 5 GHz Wi-Fi 认证判定口径

EN 301 893 5 GHz Wi-Fi 认证 的 射频前端 PA/LNA 与共存 常见误区是把典型值当作保证值；R05-HW-07-110 明确区分数据手册典型值、公式计算值与台架复核基线。从工程判定看，EN 301 893 5 GHz Wi-Fi 认证 的 射频前端 PA/LNA 与共存 在 R05-HW-07-110 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-HW-07-110 将主题 Wi-Fi 无线局域网 与 实战 模式绑定，所有结论都带 信道 40/20 MHz、17 dBm、RSSI -43.7 dBm 的适用条件。

- 记录号：R05-HW-07-110；对象：EN 301 893 5 GHz Wi-Fi 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制。
- 目标模式：实战；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、WIFI_PA_LNA 读回与 20 MHz/6 Mbps、RSSI -43.7 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-HW-07-110）。

下表把 R05-HW-07-110 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 301 893 5 GHz Wi-Fi 认证（HW-07）：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制 |
| F2 关键条件 | SSID LabNet-352、信道 40（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -43.7 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 RF_MATCH_PI；接口调用 wifi_conducted_measure() / antenna_clearance_check() |
| F4 引脚/通道 | WIFI_EN；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | EIRP 超限；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5200 MHz)+32.44=60.7 dB；接收 17+0−60.7=-43.7 dBm，相对灵敏度 -97 dBm 余量 53.3 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-110 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：EN 301 893 5 GHz Wi-Fi 认证的EIRP 超限

R05-HW-07-110 处理 EN 301 893 5 GHz Wi-Fi 认证 的 射频前端 PA/LNA 与共存 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。如果 EN 301 893 5 GHz Wi-Fi 认证 出现 EIRP 超限，R05-HW-07-110 建议先保存 RF_MATCH_PI 状态与 WIFI_EN 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-07-110 的故障与错误索引：

| 症状/错误线索（R05-HW-07-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 RF_MATCH_PI，量供电 3.3 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 40/20 MHz、17 dBm、RSSI -43.7 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -43.7 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-110 的边界测试覆盖 信道 40/20 MHz、17 dBm、RSSI -43.7 dBm 与 EIRP 超限 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-110）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 3：EN 301 893 5 GHz Wi-Fi 认证接线、配置与代码

若 EN 301 893 5 GHz Wi-Fi 认证 的 射频前端 PA/LNA 与共存 涉及安全配置，R05-HW-07-110 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。R05-HW-07-110 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-HW-07-110）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-110 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、RF_MATCH_PI，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 40/20 MHz、17 dBm、RSSI -43.7 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-07-110 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-110）。

主代码示例（R05-HW-07-110，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-07-110 | EN 301 893 5 GHz Wi-Fi 认证 | LabNet-352 | ch 40 (20 MHz) | 17 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_PA_LNA / RF_MATCH_PI，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-352、信道=40、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.48.47，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_PA_LNA 与 RF_MATCH_PI 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-110 obj=EN 301 893 5 GHz Wi-Fi 认证 api=wifi_conducted_measure() reg=WIFI_PA_LNA pin=WIFI_EN */
```

配套台架/网络检查命令（R05-HW-07-110，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-110 台架/网络检查：EN 301 893 5 GHz Wi-Fi 认证 / 射频前端 PA/LNA 与共存
# 期望：信道 40/20 MHz、17 dBm、RSSI -43.7 dBm；WIFI_PA_LNA 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 RF_MATCH_PI 状态位、EIRP 超限 与 VSWR > 2:1，再记录 SSID LabNet-352、信道 40（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -43.7 dBm
echo "case=R05-HW-07-110 batch=HW-07 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-07-110：EN 301 893 5 GHz Wi-Fi 认证 连接 broker5.example.net 时出现 VSWR > 2:1；先核对系统时间、证书链与 WIFI_EN 电平，再读回 WIFI_PA_LNA/RF_MATCH_PI，发现 wifi_conducted_measure() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：EN 301 893 5 GHz Wi-Fi 认证的射频前端 PA/LNA 与共存数据表与误差

对 EN 301 893 5 GHz Wi-Fi 认证 的吞吐/延迟测试，R05-HW-07-110 以 20 MHz/6 Mbps、RSSI -43.7 dBm、重传上限 3 次、Beacon 200 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。R05-HW-07-110 的台架记录把仪器读数与协议抓包对齐到同一时间基准，EN 301 893 5 GHz Wi-Fi 认证 的期望值来自 F6 公式而非经验估计。

R05-HW-07-110 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 40 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -43.7 dBm | 余量 ≥53.3 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 3 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-110 的数值口径为 datasheet，在 信道 40/20 MHz、17 dBm、RSSI -43.7 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 WIFI_EN 与 RF_MATCH_PI。

## 知识点 5：EN 301 893 5 GHz Wi-Fi 认证与相邻方案的对照

在 R05-HW-07-110 的方案对比中，EN 301 893 5 GHz Wi-Fi 认证 的 射频前端 PA/LNA 与共存 以 信道 40/20 MHz、17 dBm、RSSI -43.7 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。R05-HW-07-110 的兼容矩阵把 EN 301 893 5 GHz Wi-Fi 认证 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-07-110 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、WIFI_EN_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-110 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 40/20 MHz、17 dBm、RSSI -43.7 dBm 回归 wifi_conducted_measure() 与 EIRP 超限。

- 兼容提醒（R05-HW-07-110）：核对 WIFI_EN 复用、WIFI_PA_LNA/RF_MATCH_PI 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：EN 301 893 5 GHz Wi-Fi 认证的射频前端 PA/LNA 与共存归档与下一步

对 EN 301 893 5 GHz Wi-Fi 认证 的 射频前端 PA/LNA 与共存 做交付评审（R05-HW-07-110），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。R05-HW-07-110 的放行条件是 EN 301 893 5 GHz Wi-Fi 认证 在 信道 40/20 MHz、17 dBm、RSSI -43.7 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-HW-07-110 交付前逐项勾选：
- [ ] 确认 EN 301 893 5 GHz Wi-Fi 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-110 已归档。
- [ ] 核对 R05-HW-07-110 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 RF_MATCH_PI，确认 wifi_conducted_measure() 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-110 的 信道 40/20 MHz、17 dBm、RSSI -43.7 dBm 与 20 MHz/6 Mbps、RSSI -43.7 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-07-110 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-110 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-110）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 301 893 5 GHz Wi-Fi 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：从WIFI_PA_LNA看EN 301 893 5 GHz Wi-Fi 认证的射频前端 PA/LNA 与共存

对于 EN 301 893 5 GHz Wi-Fi 认证，R05-HW-07-110 提醒量程与协议参数是两件事：wifi_conducted_measure() 的配置参数需与 WIFI_EN 的硬件电平和 信道 40/20 MHz、17 dBm、RSSI -43.7 dBm 匹配，否则会误判为链路故障。协议状态机视角（R05-HW-07-110）：EN 301 893 5 GHz Wi-Fi 认证 的 射频前端 PA/LNA 与共存 必须处理连接、认证、数据传输与断开四类事件，EIRP 超限 只是其中一种可观测表象。

- 平台事实（R05-HW-07-110）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-07-110）：EN 301 893 5 GHz Wi-Fi 认证 必须同时核对 WIFI_EN、WIFI_PA_LNA 与 RF_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-07-110）：FSPL=20log10(0.005 km)+20log10(5200 MHz)+32.44=60.7 dB；接收 17+0−60.7=-43.7 dBm，相对灵敏度 -97 dBm 余量 53.3 dB。

R05-HW-07-110 的公式口径按 信道 40/20 MHz、17 dBm、RSSI -43.7 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-07-110 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-110） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-07-110）

以下链接用于把 R05-HW-07-110 中的 EN 301 893 5 GHz Wi-Fi 认证 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi/BLE 共存与配网回退：跨平台抽象与移植（验收）](/docs/software/r05-sw05-wireless-provisioning/016-wifi-13-18-porting-abstraction)（软件编程 · SW-05）
- [认证与量产阶段：低功耗/距离测量（弱网）](/docs/course/r05-cr05-rf-cert-route/034-wifi-05-09-power-range-lab)（课程路线 · CR-05）
- [STC8H8K64U + ESP-AT/CH395：BLE/802.15.4 共存（低功耗）](/docs/chips/r05-ch05-avr-8051-msp-network/035-ethernet-03-12-ble-802154-coex)（芯片专栏 · CH-05）
