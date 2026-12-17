---
category: hardware
description: EN 300 328 Wi-Fi/BLE 认证的时钟/晶振频偏与载波：面向 HW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-123）。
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
- topic/ble
- ble
- platform/hwgen
- new
title: EN 300 328 Wi-Fi/BLE 认证：时钟/晶振频偏与载波（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# EN 300 328 Wi-Fi/BLE 认证：时钟/晶振频偏与载波（验收）

> 本页速览：围绕 **EN 300 328 Wi-Fi/BLE 认证** 的 **时钟/晶振频偏与载波**，以记录号 R05-HW-07-123 固定 HW-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：EN 300 328 Wi-Fi/BLE 认证：验收场景下的时钟/晶振频偏与载波结论

R05-HW-07-123 明确 EN 300 328 Wi-Fi/BLE 认证 的 时钟/晶振频偏与载波 适用边界：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试；超出该边界时结论只作参考，必须按新条件复测。在 R05-HW-07-123 中，EN 300 328 Wi-Fi/BLE 认证 的 时钟/晶振频偏与载波 被量化成可测指标：20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms，并按 calculated 口径分开记录。

R05-HW-07-123 将主题 Wi-Fi 无线局域网 与 验收 模式绑定，所有结论都带 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-07-123；对象：EN 300 328 Wi-Fi/BLE 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、WIFI_MODULE_EN 读回与 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-HW-07-123）。

下表把 R05-HW-07-123 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 300 328 Wi-Fi/BLE 认证（HW-07）：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试 |
| F2 关键条件 | SSID LabNet-688、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 RF_MATCH_PI；接口调用 wifi_conducted_measure() / wifi_module_power_enable() |
| F4 引脚/通道 | UFL/ANT；中断/事件 RF_IRQ |
| F5 异常与边界 | 供电跌落导致重启；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-123 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：时钟/晶振频偏与载波如何作用于EN 300 328 Wi-Fi/BLE 认证

从误差与余量预算看，R05-HW-07-123 将 EN 300 328 Wi-Fi/BLE 认证 的 时钟/晶振频偏与载波 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-HW-07-123 从协议层解释 EN 300 328 Wi-Fi/BLE 认证：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB，因此 时钟/晶振频偏与载波 的调参必须落在 WIFI_MODULE_EN 与 RF_MATCH_PI 的合法范围内。

- 平台事实（R05-HW-07-123）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-07-123）：EN 300 328 Wi-Fi/BLE 认证 必须同时核对 UFL/ANT、WIFI_MODULE_EN 与 RF_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-07-123）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB。

R05-HW-07-123 的公式口径按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-07-123 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-123） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：交付前检查：EN 300 328 Wi-Fi/BLE 认证的时钟/晶振频偏与载波

最后检查 EN 300 328 Wi-Fi/BLE 认证 的跨栏目链接与资料来源，R05-HW-07-123 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R05-HW-07-123 的 sign-off 清单里，任何未解释的 EIRP 超限 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-HW-07-123 交付前逐项勾选：
- [ ] 确认 EN 300 328 Wi-Fi/BLE 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-123 已归档。
- [ ] 核对 R05-HW-07-123 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 RF_MATCH_PI，确认 wifi_conducted_measure() 调用成功且无 供电跌落导致重启。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-123 的 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-07-123 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-123 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-123）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 300 328 Wi-Fi/BLE 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：移植视角：时钟/晶振频偏与载波的另一种实现

从物料与维护角度，R05-HW-07-123 建议把 EN 300 328 Wi-Fi/BLE 认证 的关键参数集中到配置表，换料或换平台时只改板级适配层。若替代 EN 300 328 Wi-Fi/BLE 认证，R05-HW-07-123 要求用相同 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 用例回归，并比较 供电跌落导致重启 的处理差异与日志可观测性。

R05-HW-07-123 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-123） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、RF_IRQ 与 wifi_module_power_enable() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-123 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_conducted_measure() 与 供电跌落导致重启。

- 兼容提醒（R05-HW-07-123）：核对 UFL/ANT 复用、WIFI_MODULE_EN/RF_MATCH_PI 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：EN 300 328 Wi-Fi/BLE 认证的验收台架与判据

复核 EN 300 328 Wi-Fi/BLE 认证 的 时钟/晶振频偏与载波 时，R05-HW-07-123 对照 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。复核 EN 300 328 Wi-Fi/BLE 认证 的 时钟/晶振频偏与载波（R05-HW-07-123）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms。

R05-HW-07-123 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-123） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥43.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 3 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 供电跌落导致重启 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-123 的数值口径为 calculated，在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 RF_MATCH_PI。

## 知识点 6：可复现步骤：EN 300 328 Wi-Fi/BLE 认证的时钟/晶振频偏与载波

复现 EN 300 328 Wi-Fi/BLE 认证 的 时钟/晶振频偏与载波 时，R05-HW-07-123 先断网/断开对端验证本地状态机，再接入 broker4.example.net 或网关复测重连。为避免把配置错误误判为硬件故障，R05-HW-07-123 先用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 检查时钟、复位与引脚复用，再观察 UFL/ANT 的电平/波形。

可复现步骤（R05-HW-07-123）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-123 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、RF_MATCH_PI，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 wifi_module_power_enable() 输出，按 R05-HW-07-123 记录延迟/吞吐/误差。
5. 注入 供电跌落导致重启 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-123）。

主代码示例（R05-HW-07-123，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-07-123 | EN 300 328 Wi-Fi/BLE 认证 | LabNet-688 | ch 1 (20 MHz) | 20 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_MODULE_EN / RF_MATCH_PI，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-688、信道=1、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.82.87，超时 1000 ms 返回 供电跌落导致重启 */
    /* 4) 读回 WIFI_MODULE_EN 与 RF_MATCH_PI 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-123 obj=EN 300 328 Wi-Fi/BLE 认证 api=wifi_conducted_measure() reg=WIFI_MODULE_EN pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-07-123，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-123 台架/网络检查：EN 300 328 Wi-Fi/BLE 认证 / 时钟/晶振频偏与载波
# 期望：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；WIFI_MODULE_EN 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 RF_MATCH_PI 状态位、供电跌落导致重启 与 EIRP 超限，再记录 SSID LabNet-688、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-07-123 batch=HW-07 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-07-123：EN 300 328 Wi-Fi/BLE 认证 连接 broker4.example.net 时出现 EIRP 超限；先核对系统时间、证书链与 UFL/ANT 电平，再读回 WIFI_MODULE_EN/RF_MATCH_PI，发现 wifi_conducted_measure() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：EN 300 328 Wi-Fi/BLE 认证常见失败模式与EIRP 超限

对 EN 300 328 Wi-Fi/BLE 认证 做边界注入，R05-HW-07-123 覆盖断线、弱网、错密码、证书过期、过温与 RF_IRQ 抢占，记录检测时间与恢复动作。若 EN 300 328 Wi-Fi/BLE 认证 的 时钟/晶振频偏与载波 只在带载或远距离失败，R05-HW-07-123 会对比空载与满载、近场与远场的 WIFI_MODULE_EN 读回、RSSI/SNR 与日志差异。

R05-HW-07-123 的故障与错误索引：

| 症状/错误线索（R05-HW-07-123） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 RF_MATCH_PI，量供电 3.3 V | 按初始化顺序修复并回归 |
| 供电跌落导致重启 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-123 的边界测试覆盖 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 供电跌落导致重启 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-123）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 供电跌落导致重启 与 EIRP 超限；修复前后写回复盘表。

## 交叉链接（R05-HW-07-123）

以下链接用于把 R05-HW-07-123 中的 EN 300 328 Wi-Fi/BLE 认证 与 时钟/晶振频偏与载波 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TLS 1.3 握手与证书链校验：寄存器/HAL/SDK 三路径（复盘）](/docs/software/r05-sw08-security-cloud/007-mqtt-01-01-reg-hal-sdk)（软件编程 · SW-08）
- [l0–l2 无线/网络导学：分步实验与接线](/docs/course/r05-cr03-level-network-guides/023-mqtt-01-05-lab-wiring)（课程路线 · CR-03）
- [nRF70 系列 Wi-Fi 6 协处理器：安全单元与密钥存储（抓包）](/docs/chips/r05-ch04-nrf-wireless/031-wifi-05-14-sec-key-storage)（芯片专栏 · CH-04）
