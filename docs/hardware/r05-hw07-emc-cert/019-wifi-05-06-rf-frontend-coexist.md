---
category: hardware
description: 辐射发射 RE 与暗室测量的射频前端 PA/LNA 与共存：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 辐射发射 RE 与暗室测量：射频前端 PA/LNA 与共存（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 辐射发射 RE 与暗室测量：射频前端 PA/LNA 与共存（验收）

> 本页速览：围绕 **辐射发射 RE 与暗室测量** 的 **射频前端 PA/LNA 与共存**，以记录号固定 HW-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：辐射发射 RE 与暗室测量的验收结论与射频前端 PA/LNA 与共存前提

对辐射发射 RE 与暗室测量做射频前端 PA/LNA 与共存时，要求记录对象型号、WIFI_MODULE_EN 复位值、WIFI_EN 外部网络与验收条件，否则结论不可复核。明确辐射发射 RE 与暗室测量的射频前端 PA/LNA 与共存适用边界：3 m 半电波暗室 30 MHz–1 GHz 限值 40 dBµV/m（Class B），1–6 GHz 47 dBµV/m，天线水平/垂直极化转台扫描；超出该边界时结论只作参考，必须按新条件复测。

 将主题 Wi-Fi 无线局域网与验收模式绑定，所有结论都带信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：；对象：辐射发射 RE 与暗室测量（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：3 m 半电波暗室 30 MHz–1 GHz 限值 40 dBµV/m（Class B），1–6 GHz 47 dBµV/m，天线水平/垂直极化转台扫描。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、WIFI_MODULE_EN 读回与 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 辐射发射 RE 与暗室测量（HW-07）：3 m 半电波暗室 30 MHz–1 GHz 限值 40 dBµV/m（Class B），1–6 GHz 47 dBµV/m，天线水平/垂直极化转台扫描 |
| F2 关键条件 | SSID LabNet-630、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 WIFI_TEST_POINT；接口调用 antenna_clearance_check / rf_match_tune(s11_db) |
| F4 引脚/通道 | WIFI_EN；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | EIRP 超限；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -72 dBm 余量 37.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：辐射发射 RE 与暗室测量的验收台架与判据

 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。检查辐射发射 RE 与暗室测量的射频前端 PA/LNA 与共存时，用电流探头/源表测峰值与平均电流，用 rf_match_tune(s11_db) 交叉核对，偏差超过 5% 要查探头零点与采样率。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥37.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 datasheet，在信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 WIFI_EN 与 WIFI_TEST_POINT。

## 知识点 3：射频前端 PA/LNA 与共存背后的射频/协议与WIFI_MODULE_EN

在通用无线/网络硬件设计与测量上配置辐射发射 RE 与暗室测量，先通过 antenna_clearance_check 初始化，再读回 WIFI_MODULE_EN 确认时钟、信道与安全配置真正生效。提醒辐射发射 RE 与暗室测量的时序预算：FSPL 54.2 dB、链路余量 37.8 dB，超出后首当其冲的表现是 EIRP 超限。

- 平台事实：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口：辐射发射 RE 与暗室测量必须同时核对 WIFI_EN、WIFI_MODULE_EN 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -72 dBm 余量 37.8 dB。

 的公式口径按信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：辐射发射 RE 与暗室测量在带宽、功耗与覆盖间的权衡

 的兼容矩阵把辐射发射 RE 与暗室测量与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。版本对照提醒：辐射发射 RE 与暗室测量涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、WIFI_EN_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 回归 antenna_clearance_check 与 EIRP 超限。

- 兼容提醒：核对 WIFI_EN 复用、WIFI_MODULE_EN/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：辐射发射 RE 与暗室测量的射频前端 PA/LNA 与共存

 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。量产前复核辐射发射 RE 与暗室测量，建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

 交付前逐项勾选：
- [ ] 确认辐射发射 RE 与暗室测量型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT，确认 antenna_clearance_check 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测的信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms。
- [ ] 完成验收边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与供电跌落导致重启注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向辐射发射 RE 与暗室测量的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：辐射发射 RE 与暗室测量：故障定位与保护动作

如果辐射发射 RE 与暗室测量只在验收场景失败，优先核对 WIFI_EN 的电平与 WIFI_MODULE_EN 的配置回读，确认 antenna_clearance_check 返回值未吞错。面对辐射发射 RE 与暗室测量的异常，按“供电 3.3 V→共地→引脚/天线→WIFI_MODULE_EN 配置→WIFI_EN_IRQ 计数→协议状态”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 EIRP 超限 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限与供电跌落导致重启；修复前后写回复盘表。

## 知识点 7：从WIFI_MODULE_EN到antenna_clearance_check：辐射发射 RE 与暗室测量配置

下面代码块给出辐射发射 RE 与暗室测量在通用无线/网络硬件设计与测量上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。若辐射发射 RE 与暗室测量的射频前端 PA/LNA 与共存涉及安全配置，在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、WIFI_TEST_POINT，调用 antenna_clearance_check 并立即读回。
4. 以信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 rf_match_tune(s11_db) 输出，按记录延迟/吞吐/误差。
5. 注入 EIRP 超限对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 辐射发射 RE 与暗室测量 | LabNet-630 | ch 11 (20 MHz) | 20 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 WIFI_MODULE_EN / WIFI_TEST_POINT，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-630、信道=11、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.167.179，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=辐射发射 RE 与暗室测量 api=antenna_clearance_check() reg=WIFI_MODULE_EN pin=WIFI_EN */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：辐射发射 RE 与暗室测量 / 射频前端 PA/LNA 与共存
# 期望：信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；WIFI_MODULE_EN 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、EIRP 超限 与 供电跌落导致重启，再记录 SSID LabNet-630、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case= batch=HW-07 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录：辐射发射 RE 与暗室测量的验收版本首次联网即报 EIRP 超限；检查发现 WIFI_EN 复用与默认配置冲突、WIFI_MODULE_EN 写入顺序错误；按 rf_match_tune(s11_db) → antenna_clearance_check 的顺序修正并复测信道 11/20 MHz、20 dBm、RSSI -34.2 dBm，30 分钟无断连。

## 交叉链接

以下链接用于把中的辐射发射 RE 与暗室测量与射频前端 PA/LNA 与共存放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [31 实战：抓取网页数据](/docs/software/python-basics/31-project-web)（软件编程 · SW-08）
- [l3 Arduino 级联网实验：点对点通信首例](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-167)（课程路线 · CR-01）
- [RP2040 MicroPython 联网：网络协议栈与内存（复盘）](/docs/chips/r05-ch03-rp2040-network/004-mqtt-04-13-net-stack-ram)（芯片专栏 · CH-03）

---

**上一篇**：[EN 300 328 Wi-Fi/BLE 认证：台架测量与验收判据（多节点）](./018-wifi-02-20-bench-acceptance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[EN 300 328 Wi-Fi/BLE 认证：链路预算与覆盖距离（弱网）](./020-wifi-02-12-link-budget.md)
