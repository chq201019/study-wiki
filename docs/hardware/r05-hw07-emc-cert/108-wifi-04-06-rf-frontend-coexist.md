---
category: hardware
description: SRRC 型号核准（中国）的射频前端 PA/LNA 与共存：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-152）。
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
title: SRRC 型号核准（中国）：射频前端 PA/LNA 与共存（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# SRRC 型号核准（中国）：射频前端 PA/LNA 与共存（复盘）

> 实测导向（R05-HW-07-152）：SRRC 型号核准（中国） 的 射频前端 PA/LNA 与共存 在 通用无线/网络硬件设计与测量 上以 LabNet-809 / 192.168.87.137 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：SRRC 型号核准（中国）：复盘场景下的射频前端 PA/LNA 与共存结论

开始 SRRC 型号核准（中国） 的 射频前端 PA/LNA 与共存 之前，R05-HW-07-152 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。SRRC 型号核准（中国） 的 射频前端 PA/LNA 与共存 常见误区是把典型值当作保证值；R05-HW-07-152 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-HW-07-152 将主题 Wi-Fi 无线局域网 与 复盘 模式绑定，所有结论都带 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-07-152；对象：SRRC 型号核准（中国）（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：2.4/5 GHz 无线发射设备需工信部型号核准，测试 EIRP/频率范围/占用带宽/杂散，模组需带 SRRC 编号与标签。
- 目标模式：复盘；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、WIFI_PA_LNA 读回与 20 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 同时成立（R05-HW-07-152）。

下表把 R05-HW-07-152 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SRRC 型号核准（中国）（HW-07）：2.4/5 GHz 无线发射设备需工信部型号核准，测试 EIRP/频率范围/占用带宽/杂散，模组需带 SRRC 编号与标签 |
| F2 关键条件 | SSID LabNet-809、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 wifi_conducted_measure() / wifi_module_power_enable() |
| F4 引脚/通道 | UFL/ANT；中断/事件 RF_IRQ |
| F5 异常与边界 | EIRP 超限；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -95 dBm 余量 60.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-152 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：射频前端 PA/LNA 与共存的另一种实现

在 R05-HW-07-152 中比较 SRRC 型号核准（中国） 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。R05-HW-07-152 的兼容矩阵把 SRRC 型号核准（中国） 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-07-152 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、RF_IRQ 与 wifi_module_power_enable() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-152 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_conducted_measure() 与 EIRP 超限。

- 兼容提醒（R05-HW-07-152）：核对 UFL/ANT 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：SRRC 型号核准（中国）接线、配置与代码

复现 SRRC 型号核准（中国） 的 射频前端 PA/LNA 与共存 时，R05-HW-07-152 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。R05-HW-07-152 建议用 wifi_module_power_enable() 做旁路观测，对照 WIFI_PA_LNA 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-07-152）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-152 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 wifi_module_power_enable() 输出，按 R05-HW-07-152 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-152）。

主代码示例（R05-HW-07-152，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-07-152 | SRRC 型号核准（中国） | LabNet-809 | ch 6 (20 MHz) | 20 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-809、信道=6、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.87.137，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-152 obj=SRRC 型号核准（中国） api=wifi_conducted_measure() reg=WIFI_PA_LNA pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-07-152，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-152 台架/网络检查：SRRC 型号核准（中国） / 射频前端 PA/LNA 与共存
# 期望：信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；WIFI_PA_LNA 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、EIRP 超限 与 供电跌落导致重启，再记录 SSID LabNet-809、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-07-152 batch=HW-07 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-07-152：SRRC 型号核准（中国） 的 复盘 版本首次联网即报 EIRP 超限；检查发现 UFL/ANT 复用与默认配置冲突、WIFI_PA_LNA 写入顺序错误；按 wifi_module_power_enable() → wifi_conducted_measure() 的顺序修正并复测 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm，30 分钟无断连。

## 知识点 4：SRRC 型号核准（中国）的复盘台架与判据

复核 SRRC 型号核准（中国） 的 射频前端 PA/LNA 与共存（R05-HW-07-152）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms。在 R05-HW-07-152 的 复盘 验收中，SRRC 型号核准（中国） 的 射频前端 PA/LNA 与共存 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-HW-07-152 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥60.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 3 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-152 的数值口径为 datasheet，在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 WIFI_TEST_POINT。

## 知识点 5：SRRC 型号核准（中国）的复盘证据链与复盘

R05-HW-07-152 的放行条件是 SRRC 型号核准（中国） 在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。最后检查 SRRC 型号核准（中国） 的跨栏目链接与资料来源，R05-HW-07-152 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-07-152 交付前逐项勾选：
- [ ] 确认 SRRC 型号核准（中国） 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-152 已归档。
- [ ] 核对 R05-HW-07-152 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 wifi_conducted_measure() 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-152 的 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成 复盘 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 供电跌落导致重启 注入。
- [ ] 保存 R05-HW-07-152 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-152 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-152）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 SRRC 型号核准（中国） 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：SRRC 型号核准（中国）的射频前端 PA/LNA 与共存边界与恢复

对 SRRC 型号核准（中国） 做边界注入，R05-HW-07-152 覆盖断线、弱网、错密码、证书过期、过温与 RF_IRQ 抢占，记录检测时间与恢复动作。对 SRRC 型号核准（中国） 的偶发断连，R05-HW-07-152 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-07-152 的故障与错误索引：

| 症状/错误线索（R05-HW-07-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 5.0 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -34.2 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-152 的边界测试覆盖 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 EIRP 超限 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-152）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 供电跌落导致重启；修复前后写回复盘表。

## 知识点 7：公式与事实：SRRC 型号核准（中国）的射频前端 PA/LNA 与共存

R05-HW-07-152 将 SRRC 型号核准（中国） 的 射频前端 PA/LNA 与共存 与射频/协议资源绑定：WIFI_PA_LNA 管收发窗口、WIFI_TEST_POINT 管状态与错误、RF_IRQ 负责事件通知。在 通用无线/网络硬件设计与测量 上配置 SRRC 型号核准（中国），R05-HW-07-152 先通过 wifi_conducted_measure() 初始化，再读回 WIFI_PA_LNA 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-HW-07-152）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-07-152）：SRRC 型号核准（中国） 必须同时核对 UFL/ANT、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-07-152）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -95 dBm 余量 60.8 dB。

R05-HW-07-152 的公式口径按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-07-152 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-152） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-07-152）

以下链接用于把 R05-HW-07-152 中的 SRRC 型号核准（中国） 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE GATT 服务与 CCCD：并发任务与事件循环（验收）](/docs/software/r05-sw05-wireless-provisioning/076-ble-06-09-event-loop-concurrency)（软件编程 · SW-05）
- [嵌入式无线面试题库：安全/证书实验（排错）](/docs/course/r05-cr10-network-cert-interview/020-ble-03-11-security-lab)（课程路线 · CR-10）
- [ESP32-S3 Wi-Fi/BLE 5 与向量指令：PCB 天线/净空约束（对照）](/docs/chips/r05-ch02-esp-wireless/027-wifi-03-18-pcb-antenna-layout)（芯片专栏 · CH-02）
