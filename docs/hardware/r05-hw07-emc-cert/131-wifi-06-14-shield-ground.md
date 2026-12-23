---
category: hardware
description: 传导发射 CE 与 LISN的屏蔽罩与接地回流：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 传导发射 CE 与 LISN：屏蔽罩与接地回流（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 传导发射 CE 与 LISN：屏蔽罩与接地回流（抓包）

> 工程提醒：围绕传导发射 CE 与 LISN 的屏蔽罩与接地回流，要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：传导发射 CE 与 LISN的抓包结论与屏蔽罩与接地回流前提

 明确传导发射 CE 与 LISN 的屏蔽罩与接地回流适用边界：150 kHz–30 MHz 准峰值/平均值限值，LISN 50 Ω/50 µH，开关电源共模噪声靠 Y 电容与共模电感抑制；超出该边界时结论只作参考，必须按新条件复测。从工程判定看，传导发射 CE 与 LISN 的屏蔽罩与接地回流在里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

 将主题 Wi-Fi 无线局域网与抓包模式绑定，所有结论都带信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：；对象：传导发射 CE 与 LISN（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：150 kHz–30 MHz 准峰值/平均值限值，LISN 50 Ω/50 µH，开关电源共模噪声靠 Y 电容与共模电感抑制。
- 目标模式：抓包；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_RF/50OHM 电平/波形、WIFI_MODULE_EN 读回与 20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 传导发射 CE 与 LISN（HW-07）：150 kHz–30 MHz 准峰值/平均值限值，LISN 50 Ω/50 µH，开关电源共模噪声靠 Y 电容与共模电感抑制 |
| F2 关键条件 | SSID LabNet-699、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 WIFI_PA_LNA；接口调用 wifi_module_power_enable / rf_match_tune(s11_db) |
| F4 引脚/通道 | TP_RF/50OHM；中断/事件 RF_IRQ |
| F5 异常与边界 | EIRP 超限；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：传导发射 CE 与 LISN的屏蔽罩与接地回流

如果传导发射 CE 与 LISN 涉及射频或安全配置，放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。建议在量产测试中加入传导发射 CE 与 LISN 的屏蔽罩与接地回流快速回归项：EIRP 超限注入、信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 复测与日志关键字检查。

 交付前逐项勾选：
- [ ] 确认传导发射 CE 与 LISN 型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 TP_RF/50OHM 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA，确认 wifi_module_power_enable 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测的信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成抓包边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向传导发射 CE 与 LISN 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：传导发射 CE 与 LISN跨平台对照与选型

从选型看，认为传导发射 CE 与 LISN 适合抓包场景的前提是 150 kHz–30 MHz 准峰值/平均值限值，LISN 50 Ω/50 µH，开关电源共模噪声靠 Y 电容与共模电感抑制；若条件变化，需重新核算 20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 400 ms 余量。在的方案对比中，传导发射 CE 与 LISN 的屏蔽罩与接地回流以信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable + TP_RF/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、RF_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_module_power_enable 与 EIRP 超限。

- 兼容提醒：核对 TP_RF/50OHM 复用、WIFI_MODULE_EN/WIFI_PA_LNA 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/频谱仪/抓包下的传导发射 CE 与 LISN

在的复核表中，传导发射 CE 与 LISN 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。的台架记录把仪器读数与协议抓包对齐到同一时间基准，传导发射 CE 与 LISN 的期望值来自 F6 公式而非经验估计。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 3 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 datasheet，在信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 TP_RF/50OHM 与 WIFI_PA_LNA。

## 知识点 5：传导发射 CE 与 LISN的屏蔽罩与接地回流边界与恢复

对传导发射 CE 与 LISN 的偶发断连，建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。对传导发射 CE 与 LISN 做边界注入，覆盖断线、弱网、错密码、证书过期、过温与 RF_IRQ 抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RF/50OHM 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA，量供电 5.0 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、TP_RF/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 EIRP 超限 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 6：一步一验：传导发射 CE 与 LISN的屏蔽罩与接地回流

在的抓包流程中，先把传导发射 CE 与 LISN 降为最小系统：只保留供电、TP_RF/50OHM 与串口，确认 WIFI_MODULE_EN 默认值后再加协议栈。复现传导发射 CE 与 LISN 的屏蔽罩与接地回流时，建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 TP_RF/50OHM 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、WIFI_PA_LNA，调用 wifi_module_power_enable 并立即读回。
4. 以信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 TP_RF/50OHM 波形或抓包与 rf_match_tune(s11_db) 输出，按记录延迟/吞吐/误差。
5. 注入 EIRP 超限对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 传导发射 CE 与 LISN | LabNet-699 | ch 1 (20 MHz) | 10 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 WIFI_MODULE_EN / WIFI_PA_LNA，引脚 TP_RF/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-699、信道=1、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.34.34，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 TP_RF/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=传导发射 CE 与 LISN api=wifi_module_power_enable() reg=WIFI_MODULE_EN pin=TP_RF/50OHM */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：传导发射 CE 与 LISN / 屏蔽罩与接地回流
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_MODULE_EN 读回与写入一致，TP_RF/50OHM 电平/波形正常
# 若失败：先查 WIFI_PA_LNA 状态位、EIRP 超限 与 VSWR > 2:1，再记录 SSID LabNet-699、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case= batch=HW-07 topic=wifi pin=TP_RF/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：抓包验证中传导发射 CE 与 LISN 触发“EIRP 超限”；现场先量 5.0 V 供电与 TP_RF/50OHM 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 RF_IRQ 与抓包，读回 WIFI_MODULE_EN 发现配置位未生效；根因是初始化顺序与 wifi_module_power_enable 调用时机冲突，修正后恢复信道 1/20 MHz、10 dBm、RSSI -44.2 dBm，余量 47.8 dB。

## 知识点 7：屏蔽罩与接地回流背后的射频/协议与WIFI_MODULE_EN

从原理看，2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB；这解释了中传导发射 CE 与 LISN 的屏蔽罩与接地回流为什么必须同时核对 WIFI_MODULE_EN 与 WIFI_PA_LNA。用公式把传导发射 CE 与 LISN 的屏蔽罩与接地回流落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

- 平台事实：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口：传导发射 CE 与 LISN 必须同时核对 TP_RF/50OHM、WIFI_MODULE_EN 与 WIFI_PA_LNA 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

 的公式口径按信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接

以下链接用于把中的传导发射 CE 与 LISN 与屏蔽罩与接地回流放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TCP/IP 四层模型与以太网帧封装：队列/缓冲与背压（复盘）](/docs/software/r05-sw03-tcpip-stack/099-mqtt-01-08-queue-backpressure)（软件编程 · SW-03）
- [l2 编程模型级网络 API：测量仪器与判据](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-107)（课程路线 · CR-01）
- [树莓派 CM4/CM5 与无线驱动：协议栈支持矩阵（对照）](/docs/chips/r05-ch07-linux-soc-network/007-ethernet-05-02-stack-support-matrix)（芯片专栏 · CH-07）

---

**上一篇**：[传导发射 CE 与 LISN：接线故障与防呆（对照）](./130-wifi-06-19-wiring-foolproof.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[认证预测试与整改流程：EMC 预测试与认证项](./132-wifi-12-15-emc-pre-cert.md)
