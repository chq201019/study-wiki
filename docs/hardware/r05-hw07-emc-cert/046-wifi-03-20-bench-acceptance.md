---
category: hardware
description: EN 301 893 5 GHz Wi-Fi 认证的台架测量与验收判据：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- platform/hwgen
- new
title: EN 301 893 5 GHz Wi-Fi 认证：台架测量与验收判据（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# EN 301 893 5 GHz Wi-Fi 认证：台架测量与验收判据（量产）

> 本页速览：围绕 **EN 301 893 5 GHz Wi-Fi 认证** 的 **台架测量与验收判据**，以记录号固定 HW-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：EN 301 893 5 GHz Wi-Fi 认证：量产场景下的台架测量与验收判据结论

 把 EN 301 893 5 GHz Wi-Fi 认证的台架测量与验收判据当作端到端链路问题处理：从 ANT_2G4/50OHM 物理层到 wifi_conducted_measure 应用层逐段留证，任何单点假设都要被测量推翻。从工程判定看，EN 301 893 5 GHz Wi-Fi 认证的台架测量与验收判据在里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

 将主题 Wi-Fi 无线局域网与量产模式绑定，所有结论都带信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 的适用条件。

- 记录号：；对象：EN 301 893 5 GHz Wi-Fi 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、RF_MATCH_PI 读回与 20 MHz/866.7 Mbps、RSSI -46.7 dBm、重传上限 5 次、Beacon 400 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 301 893 5 GHz Wi-Fi 认证（HW-07）：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制 |
| F2 关键条件 | SSID LabNet-358、信道 40（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -46.7 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_TEST_POINT；接口调用 antenna_clearance_check / wifi_conducted_measure |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 RF_IRQ |
| F5 异常与边界 | EIRP 超限；天线净空不足效率低 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5200 MHz)+32.44=60.7 dB；接收 14+0−60.7=-46.7 dBm，相对灵敏度 -78 dBm 余量 31.3 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：台架测量与验收判据如何作用于EN 301 893 5 GHz Wi-Fi 认证

从误差与余量预算看，将 EN 301 893 5 GHz Wi-Fi 认证的台架测量与验收判据分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。从数据手册与协议规范视角，EN 301 893 5 GHz Wi-Fi 认证的台架测量与验收判据对应 RF_MATCH_PI、WIFI_TEST_POINT 与 RF_IRQ 三组资源，逐项列出位域、复位值与触发条件。

- 平台事实：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口：EN 301 893 5 GHz Wi-Fi 认证必须同时核对 ANT_2G4/50OHM、RF_MATCH_PI 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(5200 MHz)+32.44=60.7 dB；接收 14+0−60.7=-46.7 dBm，相对灵敏度 -78 dBm 余量 31.3 dB。

 的公式口径按信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：排错路径：台架测量与验收判据与WIFI_TEST_POINT

当 EN 301 893 5 GHz Wi-Fi 认证读数跳动或通信异常，优先检查供电去耦与地回流，再核对天线/匹配与信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 是否越界。在的故障树中，EN 301 893 5 GHz Wi-Fi 认证的台架测量与验收判据失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线净空不足效率低 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/866.7 Mbps、RSSI -46.7 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 与 EIRP 超限 / 天线净空不足效率低，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限与天线净空不足效率低；修复前后写回复盘表。

## 知识点 4：台架测量与验收判据选型：EN 301 893 5 GHz Wi-Fi 认证的替代与边界

若将 EN 301 893 5 GHz Wi-Fi 认证用于量产，提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。在通用无线/网络硬件设计与测量与相邻平台之间移植 EN 301 893 5 GHz Wi-Fi 认证时，先对齐供电/时钟、接口电平与协议参数，再迁移 antenna_clearance_check 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、RF_IRQ 与 wifi_conducted_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 回归 antenna_clearance_check 与 EIRP 超限。

- 兼容提醒：核对 ANT_2G4/50OHM 复用、RF_MATCH_PI/WIFI_TEST_POINT 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：EN 301 893 5 GHz Wi-Fi 认证的台架测量与验收判据

为了让第二个人复现，每次调整只改一个变量，并保存调整前后 ANT_2G4/50OHM 波形、RF_MATCH_PI 读回与串口/抓包日志。对 EN 301 893 5 GHz Wi-Fi 认证的吞吐/延迟测试，以 20 MHz/866.7 Mbps、RSSI -46.7 dBm、重传上限 5 次、Beacon 400 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 40 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -46.7 dBm | 余量 ≥31.3 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 5 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 datasheet，在信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 ANT_2G4/50OHM 与 WIFI_TEST_POINT。

## 知识点 6：EN 301 893 5 GHz Wi-Fi 认证放行清单与维护要点

如果 EN 301 893 5 GHz Wi-Fi 认证涉及射频或安全配置，放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。交付 EN 301 893 5 GHz Wi-Fi 认证的台架测量与验收判据之前，要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认 EN 301 893 5 GHz Wi-Fi 认证型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_TEST_POINT，确认 antenna_clearance_check 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测的信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 与 20 MHz/866.7 Mbps、RSSI -46.7 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成量产边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与天线净空不足效率低注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 301 893 5 GHz Wi-Fi 认证的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：一步一验：EN 301 893 5 GHz Wi-Fi 认证的台架测量与验收判据

为了复现 EN 301 893 5 GHz Wi-Fi 认证的台架测量与验收判据，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 WIFI_TEST_POINT 状态变化。执行 EN 301 893 5 GHz Wi-Fi 认证的台架测量与验收判据时，要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_TEST_POINT，调用 antenna_clearance_check 并立即读回。
4. 以信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 wifi_conducted_measure 输出，按记录延迟/吞吐/误差。
5. 注入 EIRP 超限对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | EN 301 893 5 GHz Wi-Fi 认证 | LabNet-358 | ch 40 (20 MHz) | 14 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 RF_MATCH_PI / WIFI_TEST_POINT，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-358、信道=40、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.49.109，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -65 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=EN 301 893 5 GHz Wi-Fi 认证 api=antenna_clearance_check() reg=RF_MATCH_PI pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：EN 301 893 5 GHz Wi-Fi 认证 / 台架测量与验收判据
# 期望：信道 40/20 MHz、14 dBm、RSSI -46.7 dBm；RF_MATCH_PI 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、EIRP 超限 与 天线净空不足效率低，再记录 SSID LabNet-358、信道 40（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -46.7 dBm
echo "case= batch=HW-07 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录：EN 301 893 5 GHz Wi-Fi 认证的台架测量与验收判据在信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 下偶发失败，错误为 EIRP 超限；通过抓包与日志时间对齐定位到 WIFI_TEST_POINT 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/866.7 Mbps、RSSI -46.7 dBm、重传上限 5 次、Beacon 400 ms 均回到容差内。

## 交叉链接

以下链接用于把中的 EN 301 893 5 GHz Wi-Fi 认证与台架测量与验收判据放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust smoltcp 协议栈概念：抓包/日志与故障注入（量产）](/docs/software/r05-sw02-rust-network/105-mqtt-07-11-capture-fault-inject)（软件编程 · SW-02）
- [UART 模组阶段：面试题与工程复盘（抓包）](/docs/course/r05-cr04-embedded-network-route/023-wifi-01-20-interview-review)（课程路线 · CR-04）
- [STM32F103 + ESP-AT Wi-Fi：固件/SDK 版本对照（多节点）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-035)（芯片专栏 · CH-01）

---

**上一篇**：[屏蔽罩与吸波材料：模组选型与替代对照](./045-wifi-10-18-module-selection.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SRRC 型号核准（中国）：屏蔽罩与接地回流（实战）](./047-wifi-04-14-shield-ground.md)
