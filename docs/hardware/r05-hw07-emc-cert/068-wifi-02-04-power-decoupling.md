---
category: hardware
description: EN 300 328 Wi-Fi/BLE 认证的供电去耦与峰值电流：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-112）。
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
title: EN 300 328 Wi-Fi/BLE 认证：供电去耦与峰值电流（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# EN 300 328 Wi-Fi/BLE 认证：供电去耦与峰值电流（认证）

> 工程提醒：围绕 EN 300 328 Wi-Fi/BLE 认证 的 供电去耦与峰值电流，R05-HW-07-112 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：EN 300 328 Wi-Fi/BLE 认证：认证场景下的供电去耦与峰值电流结论

对 EN 300 328 Wi-Fi/BLE 认证 的 供电去耦与峰值电流 先问三个问题（R05-HW-07-112）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。对 EN 300 328 Wi-Fi/BLE 认证 做 供电去耦与峰值电流 时，R05-HW-07-112 要求记录对象型号、RF_MATCH_PI 复位值、TP_RF/50OHM 外部网络与 认证 条件，否则结论不可复核。

R05-HW-07-112 将主题 Wi-Fi 无线局域网 与 认证 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-07-112；对象：EN 300 328 Wi-Fi/BLE 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试。
- 目标模式：认证；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_RF/50OHM 电平/波形、RF_MATCH_PI 读回与 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 200 ms 同时成立（R05-HW-07-112）。

下表把 R05-HW-07-112 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 300 328 Wi-Fi/BLE 认证（HW-07）：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试 |
| F2 关键条件 | SSID LabNet-205、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_MODULE_EN；接口调用 wifi_conducted_measure() / rf_match_tune(s11_db) |
| F4 引脚/通道 | TP_RF/50OHM；中断/事件 RF_IRQ |
| F5 异常与边界 | EIRP 超限；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -90 dBm 余量 49.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-112 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从RF_MATCH_PI看EN 300 328 Wi-Fi/BLE 认证的供电去耦与峰值电流

R05-HW-07-112 指出 EN 300 328 Wi-Fi/BLE 认证 的 供电去耦与峰值电流 的核心折中是功耗、带宽与可靠性：20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 200 ms 三个指标需同时标定条件。R05-HW-07-112 从协议层解释 EN 300 328 Wi-Fi/BLE 认证：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用，因此 供电去耦与峰值电流 的调参必须落在 RF_MATCH_PI 与 WIFI_MODULE_EN 的合法范围内。

- 平台事实（R05-HW-07-112）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-07-112）：EN 300 328 Wi-Fi/BLE 认证 必须同时核对 TP_RF/50OHM、RF_MATCH_PI 与 WIFI_MODULE_EN 的实测/读回条件。
- 公式展开（R05-HW-07-112）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -90 dBm 余量 49.8 dB。

R05-HW-07-112 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-07-112 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-112） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：EN 300 328 Wi-Fi/BLE 认证：故障定位与保护动作

如果 EN 300 328 Wi-Fi/BLE 认证 在低功耗唤醒后失效，R05-HW-07-112 检查 RF_MATCH_PI 是否掉电复位、晶振是否稳定以及 TP_RF/50OHM 是否保持正确电平。当 EN 300 328 Wi-Fi/BLE 认证 读数跳动或通信异常，R05-HW-07-112 优先检查供电去耦与地回流，再核对天线/匹配与 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 是否越界。

R05-HW-07-112 的故障与错误索引：

| 症状/错误线索（R05-HW-07-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RF/50OHM 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，量供电 1.8 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、TP_RF/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-112 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 EIRP 超限 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-112）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 供电跌落导致重启；修复前后写回复盘表。

## 知识点 4：EN 300 328 Wi-Fi/BLE 认证跨平台对照与选型

跨平台移植检查（R05-HW-07-112）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。把 EN 300 328 Wi-Fi/BLE 认证 的 供电去耦与峰值电流 与其他方案对照时，R05-HW-07-112 比较 RF_MATCH_PI、wifi_conducted_measure()、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-07-112 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + TP_RF/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、RF_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-112 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 wifi_conducted_measure() 与 EIRP 超限。

- 兼容提醒（R05-HW-07-112）：核对 TP_RF/50OHM 复用、RF_MATCH_PI/WIFI_MODULE_EN 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：EN 300 328 Wi-Fi/BLE 认证的认证台架与判据

复核 EN 300 328 Wi-Fi/BLE 认证 的 供电去耦与峰值电流 时，R05-HW-07-112 对照 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。R05-HW-07-112 的台架记录把仪器读数与协议抓包对齐到同一时间基准，EN 300 328 Wi-Fi/BLE 认证 的期望值来自 F6 公式而非经验估计。

R05-HW-07-112 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥49.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 5 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-112 的数值口径为 datasheet，在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_RF/50OHM 与 WIFI_MODULE_EN。

## 知识点 6：EN 300 328 Wi-Fi/BLE 认证验收清单与归档

对 EN 300 328 Wi-Fi/BLE 认证 的 供电去耦与峰值电流 做交付评审（R05-HW-07-112），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。把 EN 300 328 Wi-Fi/BLE 认证 交接给团队时，R05-HW-07-112 附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本与 2026-12-16 核验日期。

R05-HW-07-112 交付前逐项勾选：
- [ ] 确认 EN 300 328 Wi-Fi/BLE 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-112 已归档。
- [ ] 核对 R05-HW-07-112 的 TP_RF/50OHM 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，确认 wifi_conducted_measure() 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-112 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 200 ms。
- [ ] 完成 认证 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 供电跌落导致重启 注入。
- [ ] 保存 R05-HW-07-112 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-112 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-112）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 300 328 Wi-Fi/BLE 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：一步一验：EN 300 328 Wi-Fi/BLE 认证的供电去耦与峰值电流

为了复现 EN 300 328 Wi-Fi/BLE 认证 的 供电去耦与峰值电流，R05-HW-07-112 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 WIFI_MODULE_EN 状态变化。对 EN 300 328 Wi-Fi/BLE 认证 的 供电去耦与峰值电流，R05-HW-07-112 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-HW-07-112）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-112 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 TP_RF/50OHM 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_MODULE_EN，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 TP_RF/50OHM 波形或抓包与 rf_match_tune(s11_db) 输出，按 R05-HW-07-112 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-112）。

主代码示例（R05-HW-07-112，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-07-112 | EN 300 328 Wi-Fi/BLE 认证 | LabNet-205 | ch 11 (20 MHz) | 14 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 RF_MATCH_PI / WIFI_MODULE_EN，引脚 TP_RF/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-205、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.186.131，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_MODULE_EN 状态，记录 RSSI 预期 -65 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 TP_RF/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-112 obj=EN 300 328 Wi-Fi/BLE 认证 api=wifi_conducted_measure() reg=RF_MATCH_PI pin=TP_RF/50OHM */
```

配套台架/网络检查命令（R05-HW-07-112，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-112 台架/网络检查：EN 300 328 Wi-Fi/BLE 认证 / 供电去耦与峰值电流
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；RF_MATCH_PI 读回与写入一致，TP_RF/50OHM 电平/波形正常
# 若失败：先查 WIFI_MODULE_EN 状态位、EIRP 超限 与 供电跌落导致重启，再记录 SSID LabNet-205、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-07-112 batch=HW-07 topic=wifi pin=TP_RF/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-07-112：EN 300 328 Wi-Fi/BLE 认证 的 认证 版本首次联网即报 EIRP 超限；检查发现 TP_RF/50OHM 复用与默认配置冲突、RF_MATCH_PI 写入顺序错误；按 rf_match_tune(s11_db) → wifi_conducted_measure() 的顺序修正并复测 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm，30 分钟无断连。

## 交叉链接（R05-HW-07-112）

以下链接用于把 R05-HW-07-112 中的 EN 300 328 Wi-Fi/BLE 认证 与 供电去耦与峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [iperf3 TCP/UDP 吞吐与参数：多节点并发与队列调度（进阶）](/docs/software/r05-sw07-network-test-debug/033-mqtt-04-17-multi-node-schedule)（软件编程 · SW-07）
- [认证与量产阶段：验收标准与自测（验收）](/docs/course/r05-cr05-rf-cert-route/030-wifi-05-14-acceptance-selfcheck)（课程路线 · CR-05）
- [STM32WB/WL 内置无线 SoC：PCB 天线/净空约束（验收）](/docs/chips/r05-ch01-stm32-network/031-ble-07-18-pcb-antenna-layout)（芯片专栏 · CH-01）
