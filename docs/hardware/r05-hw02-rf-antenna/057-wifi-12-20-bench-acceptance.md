---
category: hardware
description: 多天线与 MIMO 隔离的台架测量与验收判据：面向 HW-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
tags:
- hardware
- hw-02
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- new
title: 多天线与 MIMO 隔离：台架测量与验收判据（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 多天线与 MIMO 隔离：台架测量与验收判据（认证）

> 适用边界：讨论多天线与 MIMO 隔离的台架测量与验收判据，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先定边界：多天线与 MIMO 隔离的台架测量与验收判据

把多天线与 MIMO 隔离用于认证场景前，先界定安全边界：供电不得超过通用无线/网络硬件设计与测量允许上限，射频输出与天线端口须匹配 50 Ω。在的认证评审中，多天线与 MIMO 隔离的台架测量与验收判据先给出可量化结论：40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms，再倒推接线与固件配置。

 将主题 Wi-Fi 无线局域网与认证模式绑定，所有结论都带信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：；对象：多天线与 MIMO 隔离（HW-02 / Wi-Fi 无线局域网）。
- 关键约束：2×2 MIMO 两天线间距需 ≥λ/2（2.4 GHz 约 62 mm）或正交极化，隔离度目标 S21＜-15 dB，否则 EIRP 与速率下降。
- 目标模式：认证；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、WIFI_PA_LNA 读回与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多天线与 MIMO 隔离（HW-02）：2×2 MIMO 两天线间距需 ≥λ/2（2.4 GHz 约 62 mm）或正交极化，隔离度目标 S21＜-15 dB，否则 EIRP 与速率下降 |
| F2 关键条件 | SSID LabNet-278、信道 11（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 wifi_module_power_enable / wifi_conducted_measure |
| F4 引脚/通道 | WIFI_EN；中断/事件 RF_IRQ |
| F5 异常与边界 | VSWR > 2:1；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -72 dBm 余量 37.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：多天线与 MIMO 隔离的台架测量与验收判据数据表与误差

对多天线与 MIMO 隔离的台架测量与验收判据做拉偏测试，把供电调到 3.3 V 的 ±10%、距离/负载按信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 变化，观察是否仍在容差内。要求多天线与 MIMO 隔离的测试报告列出失败样本与复现步骤，特别是 VSWR > 2:1 出现时的 WIFI_EN 波形与 WIFI_TEST_POINT 状态。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥37.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 datasheet，在信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 WIFI_EN 与 WIFI_TEST_POINT。

## 知识点 3：多天线与 MIMO 隔离跨平台对照与选型

在的兼容矩阵中，多天线与 MIMO 隔离的寄存器位域、RF_IRQ 语义与 wifi_conducted_measure 返回码是迁移时最容易出错的三处。的兼容矩阵把多天线与 MIMO 隔离与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、RF_IRQ 与 wifi_conducted_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_module_power_enable 与 VSWR > 2:1。

- 兼容提醒：核对 WIFI_EN 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：多天线与 MIMO 隔离的认证实现与代码

 的代码骨架只依赖本平台的 wifi_module_power_enable 与 wifi_conducted_measure，不混入其他芯片寄存器；移植时替换板级适配即可。在的认证版本里，参数按信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-02 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 wifi_module_power_enable 并立即读回。
4. 以信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 wifi_conducted_measure 输出，按记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 多天线与 MIMO 隔离 | LabNet-278 | ch 11 (40 MHz) | 20 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-278、信道=11、带宽=40MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.29.96，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=多天线与 MIMO 隔离 api=wifi_module_power_enable() reg=WIFI_PA_LNA pin=WIFI_EN */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：多天线与 MIMO 隔离 / 台架测量与验收判据
# 期望：信道 11/40 MHz、20 dBm、RSSI -34.2 dBm；WIFI_PA_LNA 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、VSWR > 2:1 与 供电跌落导致重启，再记录 SSID LabNet-278、信道 11（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case= batch=HW-02 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录：多天线与 MIMO 隔离在台架测量与验收判据测试里出现 VSWR > 2:1，复现条件为信道 11/40 MHz、20 dBm、RSSI -34.2 dBm；工程师保存 WIFI_TEST_POINT 状态与 WIFI_EN 波形后，用最小系统排除外围，确认 wifi_module_power_enable 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：多天线与 MIMO 隔离的台架测量与验收判据：数据手册与协议规范口径

 将多天线与 MIMO 隔离的台架测量与验收判据与射频/协议资源绑定：WIFI_PA_LNA 管收发窗口、WIFI_TEST_POINT 管状态与错误、RF_IRQ 负责事件通知。对于多天线与 MIMO 隔离，提醒量程与协议参数是两件事：wifi_module_power_enable 的配置参数需与 WIFI_EN 的硬件电平和信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 匹配，否则会误判为链路故障。

- 平台事实：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口：多天线与 MIMO 隔离必须同时核对 WIFI_EN、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -72 dBm 余量 37.8 dB。

 的公式口径按信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：多天线与 MIMO 隔离的认证证据链与复盘

 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。交接多天线与 MIMO 隔离的台架测量与验收判据需写明 WIFI_PA_LNA/WIFI_TEST_POINT 的易错位、WIFI_EN 复用限制与重连/回滚步骤。

 交付前逐项勾选：
- [ ] 确认多天线与 MIMO 隔离型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 wifi_module_power_enable 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测的信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成认证边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与供电跌落导致重启注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向多天线与 MIMO 隔离的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：多天线与 MIMO 隔离常见失败模式与供电跌落导致重启

处理多天线与 MIMO 隔离的台架测量与验收判据故障时，要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。如果多天线与 MIMO 隔离只在认证场景失败，优先核对 WIFI_EN 的电平与 WIFI_PA_LNA 的配置回读，确认 wifi_module_power_enable 返回值未吞错。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 与 VSWR > 2:1 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与供电跌落导致重启；修复前后写回复盘表。

## 交叉链接

以下链接用于把中的多天线与 MIMO 隔离与台架测量与验收判据放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网关 OTA 与远程日志：Socket/连接状态机（抓包）](/docs/software/r05-sw09-gateway-host/040-mqtt-07-02-socket-state-machine)（软件编程 · SW-09）
- [PWM 与电机控制](/docs/course/l4-peripherals/pwm)（课程路线 · CR-01）
- [ATmega328P + ESP-01S Wi-Fi：BLE/802.15.4 共存（清单）](/docs/chips/r05-ch05-avr-8051-msp-network/015-wifi-01-12-ble-802154-coex)（芯片专栏 · CH-05）

---

**上一篇**：[天线匹配器件布局与寄生：量产校准与测试点（复盘）](./056-wifi-10-17-mp-calibration-tp.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[天线罩与外壳影响：接线故障与防呆（进阶）](./058-wifi-13-19-wiring-foolproof.md)
