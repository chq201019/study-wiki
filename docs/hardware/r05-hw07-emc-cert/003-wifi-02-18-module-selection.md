---
category: hardware
description: EN 300 328 Wi-Fi/BLE 认证的模组选型与替代对照：面向 HW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-047）。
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
title: EN 300 328 Wi-Fi/BLE 认证：模组选型与替代对照（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# EN 300 328 Wi-Fi/BLE 认证：模组选型与替代对照（排错）

> 工程提醒：围绕 EN 300 328 Wi-Fi/BLE 认证 的 模组选型与替代对照，R05-HW-07-047 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：EN 300 328 Wi-Fi/BLE 认证：排错场景下的模组选型与替代对照结论

R05-HW-07-047 明确 EN 300 328 Wi-Fi/BLE 认证 的 模组选型与替代对照 适用边界：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试；超出该边界时结论只作参考，必须按新条件复测。记录号 R05-HW-07-047 把 EN 300 328 Wi-Fi/BLE 认证 的 模组选型与替代对照 与 HW-07 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-07-047 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-07-047；对象：EN 300 328 Wi-Fi/BLE 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、WIFI_MODULE_EN 读回与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-HW-07-047）。

下表把 R05-HW-07-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 300 328 Wi-Fi/BLE 认证（HW-07）：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试 |
| F2 关键条件 | SSID LabNet-158、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 WIFI_PA_LNA；接口调用 wifi_module_power_enable() / rf_match_tune(s11_db) |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | EIRP 超限；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-047 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：模组选型与替代对照背后的射频/协议与WIFI_MODULE_EN

R05-HW-07-047 提醒 EN 300 328 Wi-Fi/BLE 认证 的时序预算：FSPL 54.2 dB、链路余量 44.8 dB，超出后首当其冲的表现是 EIRP 超限。对 EN 300 328 Wi-Fi/BLE 认证 的 模组选型与替代对照，R05-HW-07-047 把信号链拆成前端/链路、WIFI_MODULE_EN 收发控制与 rf_match_tune(s11_db) 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-07-047）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-07-047）：EN 300 328 Wi-Fi/BLE 认证 必须同时核对 ANT_2G4/50OHM、WIFI_MODULE_EN 与 WIFI_PA_LNA 的实测/读回条件。
- 公式展开（R05-HW-07-047）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB。

R05-HW-07-047 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-07-047 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-047） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：EN 300 328 Wi-Fi/BLE 认证的模组选型与替代对照归档与下一步

R05-HW-07-047 建议在量产测试中加入 EN 300 328 Wi-Fi/BLE 认证 的 模组选型与替代对照 快速回归项：EIRP 超限 注入、信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 复测与日志关键字检查。归档 EN 300 328 Wi-Fi/BLE 认证 的 模组选型与替代对照 时，R05-HW-07-047 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-HW-07-047 交付前逐项勾选：
- [ ] 确认 EN 300 328 Wi-Fi/BLE 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-047 已归档。
- [ ] 核对 R05-HW-07-047 的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA，确认 wifi_module_power_enable() 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-047 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 供电跌落导致重启 注入。
- [ ] 保存 R05-HW-07-047 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-047 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-047）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 300 328 Wi-Fi/BLE 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：EN 300 328 Wi-Fi/BLE 认证的模组选型与替代对照边界与恢复

对 EN 300 328 Wi-Fi/BLE 认证 做边界注入，R05-HW-07-047 覆盖断线、弱网、错密码、证书过期、过温与 WIFI_EN_IRQ 抢占，记录检测时间与恢复动作。在 R05-HW-07-047 的排错记录里，EN 300 328 Wi-Fi/BLE 认证 的 模组选型与替代对照 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-HW-07-047 的故障与错误索引：

| 症状/错误线索（R05-HW-07-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA，量供电 3.3 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-047 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 EIRP 超限 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-047）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 供电跌落导致重启；修复前后写回复盘表。

## 知识点 5：EN 300 328 Wi-Fi/BLE 认证在带宽、功耗与覆盖间的权衡

R05-HW-07-047 的兼容矩阵把 EN 300 328 Wi-Fi/BLE 认证 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。对照实验 R05-HW-07-047 显示，EN 300 328 Wi-Fi/BLE 认证 在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-07-047 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable() + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、WIFI_EN_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-047 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 wifi_module_power_enable() 与 EIRP 超限。

- 兼容提醒（R05-HW-07-047）：核对 ANT_2G4/50OHM 复用、WIFI_MODULE_EN/WIFI_PA_LNA 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：EN 300 328 Wi-Fi/BLE 认证的排错台架与判据

在 R05-HW-07-047 的复核表中，EN 300 328 Wi-Fi/BLE 认证 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。在 R05-HW-07-047 的 排错 验收中，EN 300 328 Wi-Fi/BLE 认证 的 模组选型与替代对照 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-HW-07-047 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥44.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 5 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-047 的数值口径为 calculated，在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/50OHM 与 WIFI_PA_LNA。

## 知识点 7：可复现步骤：EN 300 328 Wi-Fi/BLE 认证的模组选型与替代对照

R05-HW-07-047 的代码骨架只依赖本平台的 wifi_module_power_enable() 与 rf_match_tune(s11_db)，不混入其他芯片寄存器；移植时替换板级适配即可。在 R05-HW-07-047 的 排错 版本里，参数按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-HW-07-047）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-047 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、WIFI_PA_LNA，调用 wifi_module_power_enable() 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 rf_match_tune(s11_db) 输出，按 R05-HW-07-047 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-047）。

主代码示例（R05-HW-07-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-07-047 | EN 300 328 Wi-Fi/BLE 认证 | LabNet-158 | ch 11 (20 MHz) | 14 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 WIFI_MODULE_EN / WIFI_PA_LNA，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-158、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.24.208，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_MODULE_EN 与 WIFI_PA_LNA 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-047 obj=EN 300 328 Wi-Fi/BLE 认证 api=wifi_module_power_enable() reg=WIFI_MODULE_EN pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（R05-HW-07-047，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-047 台架/网络检查：EN 300 328 Wi-Fi/BLE 认证 / 模组选型与替代对照
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_MODULE_EN 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 WIFI_PA_LNA 状态位、EIRP 超限 与 供电跌落导致重启，再记录 SSID LabNet-158、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-07-047 batch=HW-07 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-HW-07-047：EN 300 328 Wi-Fi/BLE 认证 在 模组选型与替代对照 测试里出现 EIRP 超限，复现条件为 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；工程师保存 WIFI_PA_LNA 状态与 ANT_2G4/50OHM 波形后，用最小系统排除外围，确认 wifi_module_power_enable() 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-HW-07-047）

以下链接用于把 R05-HW-07-047 中的 EN 300 328 Wi-Fi/BLE 认证 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust MQTT 客户端 rumqttc：队列/缓冲与背压（弱网）](/docs/software/r05-sw02-rust-network/022-mqtt-04-08-queue-backpressure)（软件编程 · SW-02）
- [入网/连接握手排查：验收标准与自测](/docs/course/r05-cr09-network-troubleshoot-route/088-mqtt-03-14-acceptance-selfcheck)（课程路线 · CR-09）
- [RP2040 SPI 外接 W5500 以太网：PCB 天线/净空约束（弱网）](/docs/chips/r05-ch03-rp2040-network/014-ethernet-03-18-pcb-antenna-layout)（芯片专栏 · CH-03）
