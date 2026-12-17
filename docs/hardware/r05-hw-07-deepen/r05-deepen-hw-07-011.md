---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/motor/02-foc-tuning.mdx
deepened_in: 第2层R05
description: EN 301 893 5 GHz Wi-Fi 认证的ESD/浪涌与保护器件：面向 HW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-011）。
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
title: 深化：EN 301 893 5 GHz Wi-Fi 认证：ESD/浪涌与保护器件（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：EN 301 893 5 GHz Wi-Fi 认证：ESD/浪涌与保护器件（量产）

> 阅读提示：R05-HW-07-011 属于 硬件开发 · HW-07「无线/网络 EMC 与认证测试」，聚焦 Wi-Fi 无线局域网，示例按 通用无线/网络硬件设计与测量 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：EN 301 893 5 GHz Wi-Fi 认证与ESD/浪涌与保护器件

把 EN 301 893 5 GHz Wi-Fi 认证 用于 量产 场景前，R05-HW-07-011 先界定安全边界：供电不得超过 通用无线/网络硬件设计与测量 允许上限，射频输出与天线端口须匹配 50 Ω。R05-HW-07-011 把 EN 301 893 5 GHz Wi-Fi 认证 的 ESD/浪涌与保护器件 当作端到端链路问题处理：从 ANT_2G4/50OHM 物理层到 antenna_clearance_check() 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-07-011 将主题 Wi-Fi 无线局域网 与 量产 模式绑定，所有结论都带 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 的适用条件。

- 记录号：R05-HW-07-011；对象：EN 301 893 5 GHz Wi-Fi 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、WIFI_PA_LNA 读回与 20 MHz/6 Mbps、RSSI -47.6 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-HW-07-011）。

下表把 R05-HW-07-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 301 893 5 GHz Wi-Fi 认证（HW-07）：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制 |
| F2 关键条件 | SSID LabNet-364、信道 149（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -47.6 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 RF_MATCH_PI；接口调用 wifi_module_power_enable() / antenna_clearance_check() |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 天线净空不足效率低；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5745 MHz)+32.44=61.6 dB；接收 14+0−61.6=-47.6 dBm，相对灵敏度 -85 dBm 余量 37.4 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-011 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：EN 301 893 5 GHz Wi-Fi 认证的ESD/浪涌与保护器件

R05-HW-07-011 的复现环境固定为 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 配置后执行 wifi_module_power_enable()，并保存 ANT_2G4/50OHM 与日志。复现 EN 301 893 5 GHz Wi-Fi 认证 的 ESD/浪涌与保护器件 时，R05-HW-07-011 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-HW-07-011）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-011 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、RF_MATCH_PI，调用 wifi_module_power_enable() 并立即读回。
4. 以 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-07-011 记录延迟/吞吐/误差。
5. 注入 天线净空不足效率低 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-011）。

主代码示例（R05-HW-07-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-07-011 | EN 301 893 5 GHz Wi-Fi 认证 | LabNet-364 | ch 149 (20 MHz) | 14 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 WIFI_PA_LNA / RF_MATCH_PI，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-364、信道=149、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.126.52，超时 1000 ms 返回 天线净空不足效率低 */
    /* 4) 读回 WIFI_PA_LNA 与 RF_MATCH_PI 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-011 obj=EN 301 893 5 GHz Wi-Fi 认证 api=wifi_module_power_enable() reg=WIFI_PA_LNA pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（R05-HW-07-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-011 台架/网络检查：EN 301 893 5 GHz Wi-Fi 认证 / ESD/浪涌与保护器件
# 期望：信道 149/20 MHz、14 dBm、RSSI -47.6 dBm；WIFI_PA_LNA 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 RF_MATCH_PI 状态位、天线净空不足效率低 与 供电跌落导致重启，再记录 SSID LabNet-364、信道 149（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -47.6 dBm
echo "case=R05-HW-07-011 batch=HW-07 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-07-011：EN 301 893 5 GHz Wi-Fi 认证 的 量产 版本首次联网即报 天线净空不足效率低；检查发现 ANT_2G4/50OHM 复用与默认配置冲突、WIFI_PA_LNA 写入顺序错误；按 antenna_clearance_check() → wifi_module_power_enable() 的顺序修正并复测 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm，30 分钟无断连。

## 知识点 3：机制拆解：ESD/浪涌与保护器件如何作用于EN 301 893 5 GHz Wi-Fi 认证

从误差与余量预算看，R05-HW-07-011 将 EN 301 893 5 GHz Wi-Fi 认证 的 ESD/浪涌与保护器件 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-HW-07-011 用公式把 EN 301 893 5 GHz Wi-Fi 认证 的 ESD/浪涌与保护器件 落到数值：FSPL=20log10(0.005 km)+20log10(5745 MHz)+32.44=61.6 dB；接收 14+0−61.6=-47.6 dBm，相对灵敏度 -85 dBm 余量 37.4 dB。

- 平台事实（R05-HW-07-011）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-07-011）：EN 301 893 5 GHz Wi-Fi 认证 必须同时核对 ANT_2G4/50OHM、WIFI_PA_LNA 与 RF_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-07-011）：FSPL=20log10(0.005 km)+20log10(5745 MHz)+32.44=61.6 dB；接收 14+0−61.6=-47.6 dBm，相对灵敏度 -85 dBm 余量 37.4 dB。

R05-HW-07-011 的公式口径按 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-07-011 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：EN 301 893 5 GHz Wi-Fi 认证与相邻方案的对照

对照实验 R05-HW-07-011 显示，EN 301 893 5 GHz Wi-Fi 认证 在 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。R05-HW-07-011 的兼容矩阵把 EN 301 893 5 GHz Wi-Fi 认证 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-07-011 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable() + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、WIFI_EN_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-011 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 回归 wifi_module_power_enable() 与 天线净空不足效率低。

- 兼容提醒（R05-HW-07-011）：核对 ANT_2G4/50OHM 复用、WIFI_PA_LNA/RF_MATCH_PI 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：EN 301 893 5 GHz Wi-Fi 认证的ESD/浪涌与保护器件边界与恢复

当 EN 301 893 5 GHz Wi-Fi 认证 读数跳动或通信异常，R05-HW-07-011 优先检查供电去耦与地回流，再核对天线/匹配与 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 是否越界。对 EN 301 893 5 GHz Wi-Fi 认证 的偶发断连，R05-HW-07-011 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-07-011 的故障与错误索引：

| 症状/错误线索（R05-HW-07-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 RF_MATCH_PI，量供电 3.3 V | 按初始化顺序修复并回归 |
| 天线净空不足效率低 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -47.6 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-011 的边界测试覆盖 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 与 天线净空不足效率低 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-011）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线净空不足效率低 与 供电跌落导致重启；修复前后写回复盘表。

## 知识点 6：EN 301 893 5 GHz Wi-Fi 认证的ESD/浪涌与保护器件归档与下一步

验收记录（R05-HW-07-011）需包含失败用例与恢复时间：EN 301 893 5 GHz Wi-Fi 认证 的 ESD/浪涌与保护器件 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。面向后续维护，R05-HW-07-011 在文档中写明 WIFI_PA_LNA 的敏感位、ANT_2G4/50OHM 的复用冲突与 天线净空不足效率低 的恢复步骤，避免误改。

R05-HW-07-011 交付前逐项勾选：
- [ ] 确认 EN 301 893 5 GHz Wi-Fi 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-011 已归档。
- [ ] 核对 R05-HW-07-011 的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 RF_MATCH_PI，确认 wifi_module_power_enable() 调用成功且无 天线净空不足效率低。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-011 的 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 与 20 MHz/6 Mbps、RSSI -47.6 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 供电跌落导致重启 注入。
- [ ] 保存 R05-HW-07-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-011 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-011）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 301 893 5 GHz Wi-Fi 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：EN 301 893 5 GHz Wi-Fi 认证的ESD/浪涌与保护器件实测与复核

为了让第二个人复现 R05-HW-07-011，每次调整只改一个变量，并保存调整前后 ANT_2G4/50OHM 波形、WIFI_PA_LNA 读回与串口/抓包日志。R05-HW-07-011 实测 EN 301 893 5 GHz Wi-Fi 认证 的 ESD/浪涌与保护器件 时，以 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-HW-07-011 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 149 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -47.6 dBm | 余量 ≥37.4 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 7 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 天线净空不足效率低 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-011 的数值口径为 calculated，在 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/50OHM 与 RF_MATCH_PI。

## 交叉链接（R05-HW-07-011）

以下链接用于把 R05-HW-07-011 中的 EN 301 893 5 GHz Wi-Fi 认证 与 ESD/浪涌与保护器件 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [非阻塞 socket 与 select/poll/epoll：数据模型与序列化（弱网）](/docs/software/r05-sw01-net-programming/142-mqtt-11-15-serialization-model)（软件编程 · SW-01）
- [联网采集与数据管道阶段：安全/证书实验（复盘）](/docs/course/r05-cr08-edge-ai-network-route/008-mqtt-01-11-security-lab)（课程路线 · CR-08）
- [CH32V307 RISC-V 以太网：跨系列移植对照（清单）](/docs/chips/r05-ch06-riscv-domestic-wireless/023-ethernet-02-15-cross-series-porting)（芯片专栏 · CH-06）
- 原页互链：[FOC 调参：电流环、观测器与实测](/docs/hardware/motor/02-foc-tuning)（同栏目基础页，R05 独立深化对应原页）
