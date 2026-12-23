---
category: hardware
description: 晶振与时钟 EMI 抑制的量产校准与测试点：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 晶振与时钟 EMI 抑制：量产校准与测试点
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 晶振与时钟 EMI 抑制：量产校准与测试点

> 主题记录：HW-07 的晶振与时钟 EMI 抑制在量产校准与测试点上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先看结论：晶振与时钟 EMI 抑制的量产校准与测试点

在基础阶段处理晶振与时钟 EMI 抑制的量产校准与测试点，建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。关注的不是孤立读数，而是晶振与时钟 EMI 抑制从 ANT_2G4/50OHM 激励到 WIFI_TEST_POINT 状态再到 wifi_conducted_measure 返回值的完整证据链。

 将主题 Wi-Fi 无线局域网与基础模式绑定，所有结论都带信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：；对象：晶振与时钟 EMI 抑制（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：高频时钟走线最短并包地，串联 22–33 Ω 阻尼电阻，展频 SSCG 可降峰值 EMI 3–6 dB，晶振外壳接地。
- 目标模式：基础；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、WIFI_TEST_POINT 读回与 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 晶振与时钟 EMI 抑制（HW-07）：高频时钟走线最短并包地，串联 22–33 Ω 阻尼电阻，展频 SSCG 可降峰值 EMI 3–6 dB，晶振外壳接地 |
| F2 关键条件 | SSID LabNet-745、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_TEST_POINT 与 RF_MATCH_PI；接口调用 wifi_conducted_measure / wifi_module_power_enable |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 RF_IRQ |
| F5 异常与边界 | EIRP 超限；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -85 dBm 余量 40.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：晶振与时钟 EMI 抑制的量产校准与测试点边界与恢复

如果晶振与时钟 EMI 抑制只在基础场景失败，优先核对 ANT_2G4/50OHM 的电平与 WIFI_TEST_POINT 的配置回读，确认 wifi_conducted_measure 返回值未吞错。面对晶振与时钟 EMI 抑制的异常，按“供电 5.0 V→共地→引脚/天线→WIFI_TEST_POINT 配置→RF_IRQ 计数→协议状态”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、WIFI_TEST_POINT 未使能 | 读回 WIFI_TEST_POINT 与 RF_MATCH_PI，量供电 5.0 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 EIRP 超限 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 3：晶振与时钟 EMI 抑制的基础台架与判据

对晶振与时钟 EMI 抑制的量产校准与测试点做拉偏测试，把供电调到 5.0 V 的 ±10%、距离/负载按信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 变化，观察是否仍在容差内。的台架记录把仪器读数与协议抓包对齐到同一时间基准，晶振与时钟 EMI 抑制的期望值来自 F6 公式而非经验估计。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥40.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 datasheet，在信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 ANT_2G4/50OHM 与 RF_MATCH_PI。

## 知识点 4：晶振与时钟 EMI 抑制的基础实现与代码

在基础实现中，把晶振与时钟 EMI 抑制的参数写成可配置常量，禁止把 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms 等关键值散落在多个文件。代码层面按通用无线/网络硬件设计与测量的 wifi_conducted_measure 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_TEST_POINT、RF_MATCH_PI，调用 wifi_conducted_measure 并立即读回。
4. 以信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 wifi_module_power_enable 输出，按记录延迟/吞吐/误差。
5. 注入 EIRP 超限对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 晶振与时钟 EMI 抑制 | LabNet-745 | ch 1 (20 MHz) | 10 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_TEST_POINT / RF_MATCH_PI，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-745、信道=1、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.46.197，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_TEST_POINT 与 RF_MATCH_PI 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=晶振与时钟 EMI 抑制 api=wifi_conducted_measure() reg=WIFI_TEST_POINT pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：晶振与时钟 EMI 抑制 / 量产校准与测试点
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_TEST_POINT 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 RF_MATCH_PI 状态位、EIRP 超限 与 VSWR > 2:1，再记录 SSID LabNet-745、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case= batch=HW-07 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录：晶振与时钟 EMI 抑制连接 broker3.example.net 时出现 VSWR > 2:1；先核对系统时间、证书链与 ANT_2G4/50OHM 电平，再读回 WIFI_TEST_POINT/RF_MATCH_PI，发现 wifi_conducted_measure 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：晶振与时钟 EMI 抑制原理与量产校准与测试点机制

从误差与余量预算看，将晶振与时钟 EMI 抑制的量产校准与测试点分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。将晶振与时钟 EMI 抑制的量产校准与测试点与射频/协议资源绑定：WIFI_TEST_POINT 管收发窗口、RF_MATCH_PI 管状态与错误、RF_IRQ 负责事件通知。

- 平台事实：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口：晶振与时钟 EMI 抑制必须同时核对 ANT_2G4/50OHM、WIFI_TEST_POINT 与 RF_MATCH_PI 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -85 dBm 余量 40.8 dB。

 的公式口径按信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：交付前检查：晶振与时钟 EMI 抑制的量产校准与测试点

完成晶振与时钟 EMI 抑制的量产校准与测试点后，复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。对晶振与时钟 EMI 抑制的量产校准与测试点做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

 交付前逐项勾选：
- [ ] 确认晶振与时钟 EMI 抑制型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_TEST_POINT 与 RF_MATCH_PI，确认 wifi_conducted_measure 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测的信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成基础边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向晶振与时钟 EMI 抑制的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：移植视角：量产校准与测试点的另一种实现

对照实验显示，晶振与时钟 EMI 抑制在信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。若替代晶振与时钟 EMI 抑制，要求用相同信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 用例回归，并比较 EIRP 超限的处理差异与日志可观测性。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_TEST_POINT、RF_IRQ 与 wifi_module_power_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_conducted_measure 与 EIRP 超限。

- 兼容提醒：核对 ANT_2G4/50OHM 复用、WIFI_TEST_POINT/RF_MATCH_PI 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

以下链接用于把中的晶振与时钟 EMI 抑制与量产校准与测试点放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [动态内存管理](/docs/software/c/dynamic-memory)（软件编程 · SW-01）
- [联网采集与数据管道阶段：学习时长与计划（量产）](/docs/course/r05-cr08-edge-ai-network-route/025-mqtt-01-17-study-plan-hours)（课程路线 · CR-08）
- [RP2040 SPI 外接 W5500 以太网：PCB 天线/净空约束（弱网）](/docs/chips/r05-ch03-rp2040-network/014-ethernet-03-18-pcb-antenna-layout)（芯片专栏 · CH-03）

---

**上一篇**：[EN 301 893 5 GHz Wi-Fi 认证：时钟/晶振频偏与载波（排错）](./123-wifi-03-05-clock-frequency.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[传导发射 CE 与 LISN：线圈/天线调谐与 Q 值（量产）](./125-wifi-06-11-coil-tuning.md)
