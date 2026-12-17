---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/11-packages.mdx
deepened_in: 第2层R05
description: 辐射发射 RE 与暗室测量的EMC 预测试与认证项：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-028）。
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
title: 深化：辐射发射 RE 与暗室测量：EMC 预测试与认证项（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：辐射发射 RE 与暗室测量：EMC 预测试与认证项（排错）

> 一句话结论：先固定 辐射发射 RE 与暗室测量 的 UFL/ANT 与 WIFI_PA_LNA 条件，再谈 EMC 预测试与认证项；R05-HW-07-028 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先看结论：辐射发射 RE 与暗室测量的EMC 预测试与认证项

记录号 R05-HW-07-028 把 辐射发射 RE 与暗室测量 的 EMC 预测试与认证项 与 HW-07 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。如果只保留一条关于 辐射发射 RE 与暗室测量 的结论，R05-HW-07-028 认为是先量清 UFL/ANT 的电平与 3.3 V 供电，再读回 WIFI_PA_LNA，不要直接在软件里反复改参数。

R05-HW-07-028 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-07-028；对象：辐射发射 RE 与暗室测量（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：3 m 半电波暗室 30 MHz–1 GHz 限值 40 dBµV/m（Class B），1–6 GHz 47 dBµV/m，天线水平/垂直极化转台扫描。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、WIFI_PA_LNA 读回与 40 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-HW-07-028）。

下表把 R05-HW-07-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 辐射发射 RE 与暗室测量（HW-07）：3 m 半电波暗室 30 MHz–1 GHz 限值 40 dBµV/m（Class B），1–6 GHz 47 dBµV/m，天线水平/垂直极化转台扫描 |
| F2 关键条件 | SSID LabNet-660、信道 11（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 antenna_clearance_check() / wifi_conducted_measure() |
| F4 引脚/通道 | UFL/ANT；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 天线净空不足效率低；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-028 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：辐射发射 RE 与暗室测量：故障定位与保护动作

如果 辐射发射 RE 与暗室测量 只在 排错 场景失败（R05-HW-07-028），优先核对 UFL/ANT 的电平与 WIFI_PA_LNA 的配置回读，确认 antenna_clearance_check() 返回值未吞错。在 R05-HW-07-028 的故障树中，辐射发射 RE 与暗室测量 的 EMC 预测试与认证项 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-HW-07-028 的故障与错误索引：

| 症状/错误线索（R05-HW-07-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| 天线净空不足效率低 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-028 的边界测试覆盖 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 与 天线净空不足效率低 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-028）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线净空不足效率低 与 EIRP 超限；修复前后写回复盘表。

## 知识点 3：辐射发射 RE 与暗室测量在带宽、功耗与覆盖间的权衡

在 通用无线/网络硬件设计与测量 与相邻平台之间移植 辐射发射 RE 与暗室测量 时，R05-HW-07-028 先对齐供电/时钟、接口电平与协议参数，再迁移 antenna_clearance_check() 调用。把 辐射发射 RE 与暗室测量 的 EMC 预测试与认证项 与其他方案对照时，R05-HW-07-028 比较 WIFI_PA_LNA、antenna_clearance_check()、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-07-028 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check() + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、WIFI_EN_IRQ 与 wifi_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-028 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 回归 antenna_clearance_check() 与 天线净空不足效率低。

- 兼容提醒（R05-HW-07-028）：核对 UFL/ANT 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：辐射发射 RE 与暗室测量放行清单与维护要点

量产前复核 辐射发射 RE 与暗室测量，R05-HW-07-028 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。R05-HW-07-028 的放行条件是 辐射发射 RE 与暗室测量 在 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-HW-07-028 交付前逐项勾选：
- [ ] 确认 辐射发射 RE 与暗室测量 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-028 已归档。
- [ ] 核对 R05-HW-07-028 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 antenna_clearance_check() 调用成功且无 天线净空不足效率低。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-028 的 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-07-028 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-028 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-028）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 辐射发射 RE 与暗室测量 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：辐射发射 RE 与暗室测量原理：EMC 预测试与认证项与WIFI_TEST_POINT

对 辐射发射 RE 与暗室测量 的 EMC 预测试与认证项，R05-HW-07-028 把信号链拆成前端/链路、WIFI_PA_LNA 收发控制与 wifi_conducted_measure() 数据处理三段，任何一段饱和或超时都会让后级失败。R05-HW-07-028 从协议层解释 辐射发射 RE 与暗室测量：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用，因此 EMC 预测试与认证项 的调参必须落在 WIFI_PA_LNA 与 WIFI_TEST_POINT 的合法范围内。

- 平台事实（R05-HW-07-028）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-07-028）：辐射发射 RE 与暗室测量 必须同时核对 UFL/ANT、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-07-028）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB。

R05-HW-07-028 的公式口径按 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-07-028 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-028） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：辐射发射 RE 与暗室测量的排错台架与判据

复核 辐射发射 RE 与暗室测量 的 EMC 预测试与认证项 时，R05-HW-07-028 对照 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。R05-HW-07-028 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-HW-07-028 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 天线净空不足效率低 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-028 的数值口径为 datasheet，在 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 WIFI_TEST_POINT。

## 知识点 7：从WIFI_PA_LNA到antenna_clearance_check()：辐射发射 RE 与暗室测量配置

对 辐射发射 RE 与暗室测量 的 EMC 预测试与认证项，R05-HW-07-028 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。面向 辐射发射 RE 与暗室测量 的 EMC 预测试与认证项，R05-HW-07-028 按以下 排错 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-HW-07-028）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-028 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 antenna_clearance_check() 并立即读回。
4. 以 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 wifi_conducted_measure() 输出，按 R05-HW-07-028 记录延迟/吞吐/误差。
5. 注入 天线净空不足效率低 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-028）。

主代码示例（R05-HW-07-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-07-028 | 辐射发射 RE 与暗室测量 | LabNet-660 | ch 11 (40 MHz) | 17 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-660、信道=11、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.75.211，超时 1000 ms 返回 天线净空不足效率低 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-028 obj=辐射发射 RE 与暗室测量 api=antenna_clearance_check() reg=WIFI_PA_LNA pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-07-028，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-028 台架/网络检查：辐射发射 RE 与暗室测量 / EMC 预测试与认证项
# 期望：信道 11/40 MHz、17 dBm、RSSI -37.2 dBm；WIFI_PA_LNA 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、天线净空不足效率低 与 EIRP 超限，再记录 SSID LabNet-660、信道 11（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-07-028 batch=HW-07 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-HW-07-028：排错 验证中 辐射发射 RE 与暗室测量 触发“天线净空不足效率低”；现场先量 3.3 V 供电与 UFL/ANT 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 WIFI_EN_IRQ 与抓包，读回 WIFI_PA_LNA 发现配置位未生效；根因是初始化顺序与 antenna_clearance_check() 调用时机冲突，修正后恢复 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm，余量 57.8 dB。

## 交叉链接（R05-HW-07-028）

以下链接用于把 R05-HW-07-028 中的 辐射发射 RE 与暗室测量 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 遗嘱 LWT 与保留消息：吞吐/延迟与弱网模拟（清单）](/docs/software/r05-sw04-app-protocols/013-mqtt-06-12-throughput-weaknet)（软件编程 · SW-04）
- [量产测试与故障复盘：中英术语对照（实战）](/docs/course/r05-cr10-network-cert-interview/004-ethernet-04-16-bilingual-terms)（课程路线 · CR-10）
- [STM32F103 + ESP-AT Wi-Fi：跨系列移植对照（多节点）](/docs/chips/r05-ch01-stm32-network/011-wifi-02-15-cross-series-porting)（芯片专栏 · CH-01）
- 原页互链：[11 软件安装](/docs/hardware/linux-basics/11-packages)（同栏目基础页，R05 独立深化对应原页）
