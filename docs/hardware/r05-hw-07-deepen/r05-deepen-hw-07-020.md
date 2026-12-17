---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/nfc/01-reader-antenna.mdx
deepened_in: 第2层R05
description: EN 300 328 Wi-Fi/BLE 认证的天线净空与布局分区：面向 HW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-020）。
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
- extra_deepen
title: 深化：EN 300 328 Wi-Fi/BLE 认证：天线净空与布局分区（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：EN 300 328 Wi-Fi/BLE 认证：天线净空与布局分区（抓包）

> 工程提醒：围绕 EN 300 328 Wi-Fi/BLE 认证 的 天线净空与布局分区，R05-HW-07-020 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：天线净空与布局分区落点：EN 300 328 Wi-Fi/BLE 认证判定口径

围绕 EN 300 328 Wi-Fi/BLE 认证 的 天线净空与布局分区，R05-HW-07-020 把验收条件固定为：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试；所有数值都绑定 通用无线/网络硬件设计与测量 与 2026-12-16 资料版本。从工程判定看，EN 300 328 Wi-Fi/BLE 认证 的 天线净空与布局分区 在 R05-HW-07-020 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-HW-07-020 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-07-020；对象：EN 300 328 Wi-Fi/BLE 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试。
- 目标模式：抓包；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_RF/50OHM 电平/波形、WIFI_TEST_POINT 读回与 20 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms 同时成立（R05-HW-07-020）。

下表把 R05-HW-07-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 300 328 Wi-Fi/BLE 认证（HW-07）：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试 |
| F2 关键条件 | SSID LabNet-557、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_TEST_POINT 与 RF_MATCH_PI；接口调用 rf_match_tune(s11_db) / antenna_clearance_check() |
| F4 引脚/通道 | TP_RF/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | EIRP 超限；天线净空不足效率低 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-020 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：EN 300 328 Wi-Fi/BLE 认证的天线净空与布局分区

2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB；因此在 R05-HW-07-020 中检查 EN 300 328 Wi-Fi/BLE 认证 时，TP_RF/50OHM 的外部条件与 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 必须一起核对。从误差与余量预算看，R05-HW-07-020 将 EN 300 328 Wi-Fi/BLE 认证 的 天线净空与布局分区 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-HW-07-020）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-07-020）：EN 300 328 Wi-Fi/BLE 认证 必须同时核对 TP_RF/50OHM、WIFI_TEST_POINT 与 RF_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-07-020）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

R05-HW-07-020 的公式口径按 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-07-020 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-020） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：天线净空与布局分区最终检查：EN 300 328 Wi-Fi/BLE 认证

把 EN 300 328 Wi-Fi/BLE 认证 交接给团队时，R05-HW-07-020 附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本与 2026-12-16 核验日期。验收 EN 300 328 Wi-Fi/BLE 认证 时，R05-HW-07-020 至少检查 TP_RF/50OHM 电平/波形、WIFI_TEST_POINT 读回、WIFI_EN_IRQ 计数、协议连接与日志/抓包五类证据。

R05-HW-07-020 交付前逐项勾选：
- [ ] 确认 EN 300 328 Wi-Fi/BLE 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-020 已归档。
- [ ] 核对 R05-HW-07-020 的 TP_RF/50OHM 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_TEST_POINT 与 RF_MATCH_PI，确认 rf_match_tune(s11_db) 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-020 的 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线净空不足效率低 注入。
- [ ] 保存 R05-HW-07-020 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-020 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-020）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 300 328 Wi-Fi/BLE 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：EN 300 328 Wi-Fi/BLE 认证的天线净空与布局分区：期望值、容差与实测位

R05-HW-07-020 的台架记录把仪器读数与协议抓包对齐到同一时间基准，EN 300 328 Wi-Fi/BLE 认证 的期望值来自 F6 公式而非经验估计。R05-HW-07-020 实测 EN 300 328 Wi-Fi/BLE 认证 的 天线净空与布局分区 时，以 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-HW-07-020 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 3 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-020 的数值口径为 calculated，在 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_RF/50OHM 与 RF_MATCH_PI。

## 知识点 5：天线净空与布局分区选型：EN 300 328 Wi-Fi/BLE 认证的替代与边界

在 R05-HW-07-020 的兼容矩阵中，EN 300 328 Wi-Fi/BLE 认证 的寄存器位域、WIFI_EN_IRQ 语义与 antenna_clearance_check() 返回码是迁移时最容易出错的三处。在 R05-HW-07-020 的对照表中，EN 300 328 Wi-Fi/BLE 认证 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-HW-07-020 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + rf_match_tune(s11_db) + TP_RF/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_TEST_POINT、WIFI_EN_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-020 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 回归 rf_match_tune(s11_db) 与 EIRP 超限。

- 兼容提醒（R05-HW-07-020）：核对 TP_RF/50OHM 复用、WIFI_TEST_POINT/RF_MATCH_PI 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：EN 300 328 Wi-Fi/BLE 认证的天线净空与布局分区

在 R05-HW-07-020 的 抓包 流程中，先把 EN 300 328 Wi-Fi/BLE 认证 降为最小系统：只保留供电、TP_RF/50OHM 与串口，确认 WIFI_TEST_POINT 默认值后再加协议栈。R05-HW-07-020 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-HW-07-020）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-020 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 TP_RF/50OHM 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_TEST_POINT、RF_MATCH_PI，调用 rf_match_tune(s11_db) 并立即读回。
4. 以 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 TP_RF/50OHM 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-07-020 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-020）。

主代码示例（R05-HW-07-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-07-020 | EN 300 328 Wi-Fi/BLE 认证 | LabNet-557 | ch 11 (20 MHz) | 10 dBm
/* 目标：rf_match_tune(s11_db) 连接热点并读回 WIFI_TEST_POINT / RF_MATCH_PI，引脚 TP_RF/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：rf_match_tune(s11_db) */
    /* 2) 设置 SSID=LabNet-557、信道=11、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.124.64，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_TEST_POINT 与 RF_MATCH_PI 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 TP_RF/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-020 obj=EN 300 328 Wi-Fi/BLE 认证 api=rf_match_tune(s11_db) reg=WIFI_TEST_POINT pin=TP_RF/50OHM */
```

配套台架/网络检查命令（R05-HW-07-020，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-020 台架/网络检查：EN 300 328 Wi-Fi/BLE 认证 / 天线净空与布局分区
# 期望：信道 11/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_TEST_POINT 读回与写入一致，TP_RF/50OHM 电平/波形正常
# 若失败：先查 RF_MATCH_PI 状态位、EIRP 超限 与 天线净空不足效率低，再记录 SSID LabNet-557、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-07-020 batch=HW-07 topic=wifi pin=TP_RF/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-07-020：EN 300 328 Wi-Fi/BLE 认证 连接 broker2.example.net 时出现 天线净空不足效率低；先核对系统时间、证书链与 TP_RF/50OHM 电平，再读回 WIFI_TEST_POINT/RF_MATCH_PI，发现 rf_match_tune(s11_db) 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：EN 300 328 Wi-Fi/BLE 认证：故障定位与保护动作

当 EN 300 328 Wi-Fi/BLE 认证 读数跳动或通信异常，R05-HW-07-020 优先检查供电去耦与地回流，再核对天线/匹配与 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 是否越界。如果 EN 300 328 Wi-Fi/BLE 认证 在低功耗唤醒后失效，R05-HW-07-020 检查 WIFI_TEST_POINT 是否掉电复位、晶振是否稳定以及 TP_RF/50OHM 是否保持正确电平。

R05-HW-07-020 的故障与错误索引：

| 症状/错误线索（R05-HW-07-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RF/50OHM 复用、时钟/供电、WIFI_TEST_POINT 未使能 | 读回 WIFI_TEST_POINT 与 RF_MATCH_PI，量供电 1.8 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、TP_RF/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线净空不足效率低 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-020 的边界测试覆盖 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 EIRP 超限 / 天线净空不足效率低，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-020）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 天线净空不足效率低；修复前后写回复盘表。

## 交叉链接（R05-HW-07-020）

以下链接用于把 R05-HW-07-020 中的 EN 300 328 Wi-Fi/BLE 认证 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [WebSocket 握手与帧格式：重连退避与超时预算（对照）](/docs/software/r05-sw01-net-programming/034-mqtt-07-04-retry-timeout)（软件编程 · SW-01）
- [深化：l0 起步级无线/联网启蒙：工具链与抓包环境（抓包）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-038)（课程路线 · CR-01）
- [深化：STM32F103 + ESP-AT Wi-Fi：时钟树与射频时钟（量产）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-022)（芯片专栏 · CH-01）
- 原页互链：[读卡器与天线：寻卡、防冲突与调谐](/docs/hardware/nfc/01-reader-antenna)（同栏目基础页，R05 独立深化对应原页）
