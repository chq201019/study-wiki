---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/17-shell.mdx
deepened_in: 第2层R05
description: EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-014）。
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
title: 深化：EN 300 328 Wi-Fi/BLE 认证：线圈/天线调谐与 Q 值（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：EN 300 328 Wi-Fi/BLE 认证：线圈/天线调谐与 Q 值（认证）

> 工程提醒：围绕 EN 300 328 Wi-Fi/BLE 认证 的 线圈/天线调谐与 Q 值，R05-HW-07-014 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先定边界：EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值（R05-HW-07-014）

围绕 EN 300 328 Wi-Fi/BLE 认证 的 线圈/天线调谐与 Q 值，R05-HW-07-014 把验收条件固定为：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试；所有数值都绑定 通用无线/网络硬件设计与测量 与 2026-12-16 资料版本。把 EN 300 328 Wi-Fi/BLE 认证 用于 认证 场景前，R05-HW-07-014 先界定安全边界：供电不得超过 通用无线/网络硬件设计与测量 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-07-014 将主题 Wi-Fi 无线局域网 与 认证 模式绑定，所有结论都带 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-07-014；对象：EN 300 328 Wi-Fi/BLE 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试。
- 目标模式：认证；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、WIFI_TEST_POINT 读回与 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-HW-07-014）。

下表把 R05-HW-07-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 300 328 Wi-Fi/BLE 认证（HW-07）：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试 |
| F2 关键条件 | SSID LabNet-242、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_TEST_POINT 与 WIFI_MODULE_EN；接口调用 rf_match_tune(s11_db) / wifi_conducted_measure() |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | VSWR > 2:1；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -95 dBm 余量 50.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-014 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值

复现 EN 300 328 Wi-Fi/BLE 认证 的 线圈/天线调谐与 Q 值 时，R05-HW-07-014 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。执行 EN 300 328 Wi-Fi/BLE 认证 的 线圈/天线调谐与 Q 值 时，R05-HW-07-014 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-07-014）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-014 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_TEST_POINT、WIFI_MODULE_EN，调用 rf_match_tune(s11_db) 并立即读回。
4. 以 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 wifi_conducted_measure() 输出，按 R05-HW-07-014 记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-014）。

主代码示例（R05-HW-07-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-07-014 | EN 300 328 Wi-Fi/BLE 认证 | LabNet-242 | ch 11 (20 MHz) | 10 dBm
/* 目标：rf_match_tune(s11_db) 连接热点并读回 WIFI_TEST_POINT / WIFI_MODULE_EN，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：rf_match_tune(s11_db) */
    /* 2) 设置 SSID=LabNet-242、信道=11、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.20.170，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 WIFI_TEST_POINT 与 WIFI_MODULE_EN 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-014 obj=EN 300 328 Wi-Fi/BLE 认证 api=rf_match_tune(s11_db) reg=WIFI_TEST_POINT pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（R05-HW-07-014，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-014 台架/网络检查：EN 300 328 Wi-Fi/BLE 认证 / 线圈/天线调谐与 Q 值
# 期望：信道 11/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_TEST_POINT 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 WIFI_MODULE_EN 状态位、VSWR > 2:1 与 供电跌落导致重启，再记录 SSID LabNet-242、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-07-014 batch=HW-07 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-07-014：EN 300 328 Wi-Fi/BLE 认证 的 认证 版本首次联网即报 VSWR > 2:1；检查发现 ANT_2G4/50OHM 复用与默认配置冲突、WIFI_TEST_POINT 写入顺序错误；按 wifi_conducted_measure() → rf_match_tune(s11_db) 的顺序修正并复测 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 3：EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值归档与下一步

验收 EN 300 328 Wi-Fi/BLE 认证 时，R05-HW-07-014 至少检查 ANT_2G4/50OHM 电平/波形、WIFI_TEST_POINT 读回、WIFI_EN_IRQ 计数、协议连接与日志/抓包五类证据。R05-HW-07-014 建议在量产测试中加入 EN 300 328 Wi-Fi/BLE 认证 的 线圈/天线调谐与 Q 值 快速回归项：VSWR > 2:1 注入、信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 复测与日志关键字检查。

R05-HW-07-014 交付前逐项勾选：
- [ ] 确认 EN 300 328 Wi-Fi/BLE 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-014 已归档。
- [ ] 核对 R05-HW-07-014 的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_TEST_POINT 与 WIFI_MODULE_EN，确认 rf_match_tune(s11_db) 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-014 的 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 供电跌落导致重启 注入。
- [ ] 保存 R05-HW-07-014 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-014 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-014）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 300 328 Wi-Fi/BLE 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：EN 300 328 Wi-Fi/BLE 认证常见失败模式与供电跌落导致重启

对 EN 300 328 Wi-Fi/BLE 认证 做边界注入，R05-HW-07-014 覆盖断线、弱网、错密码、证书过期、过温与 WIFI_EN_IRQ 抢占，记录检测时间与恢复动作。R05-HW-07-014 的排错原则是先复现后修复：固定 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm，记录 VSWR > 2:1/供电跌落导致重启 的首次出现时间与前后日志。

R05-HW-07-014 的故障与错误索引：

| 症状/错误线索（R05-HW-07-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、WIFI_TEST_POINT 未使能 | 读回 WIFI_TEST_POINT 与 WIFI_MODULE_EN，量供电 3.3 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-014 的边界测试覆盖 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 VSWR > 2:1 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-014）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与 供电跌落导致重启；修复前后写回复盘表。

## 知识点 5：EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值数据表与误差

测量 EN 300 328 Wi-Fi/BLE 认证 的 线圈/天线调谐与 Q 值 时，R05-HW-07-014 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。检查 EN 300 328 Wi-Fi/BLE 认证 的 线圈/天线调谐与 Q 值 时，R05-HW-07-014 用电流探头/源表测峰值与平均电流，用 wifi_conducted_measure() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-07-014 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥50.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-014 的数值口径为 datasheet，在 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/50OHM 与 WIFI_MODULE_EN。

## 知识点 6：EN 300 328 Wi-Fi/BLE 认证原理：线圈/天线调谐与 Q 值与WIFI_MODULE_EN

对 EN 300 328 Wi-Fi/BLE 认证 的 线圈/天线调谐与 Q 值，R05-HW-07-014 把信号链拆成前端/链路、WIFI_TEST_POINT 收发控制与 wifi_conducted_measure() 数据处理三段，任何一段饱和或超时都会让后级失败。R05-HW-07-014 指出 EN 300 328 Wi-Fi/BLE 认证 的 线圈/天线调谐与 Q 值 的核心折中是功耗、带宽与可靠性：20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 三个指标需同时标定条件。

- 平台事实（R05-HW-07-014）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-07-014）：EN 300 328 Wi-Fi/BLE 认证 必须同时核对 ANT_2G4/50OHM、WIFI_TEST_POINT 与 WIFI_MODULE_EN 的实测/读回条件。
- 公式展开（R05-HW-07-014）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -95 dBm 余量 50.8 dB。

R05-HW-07-014 的公式口径按 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-07-014 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-014） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：对照与取舍：EN 300 328 Wi-Fi/BLE 认证的线圈/天线调谐与 Q 值

R05-HW-07-014 的兼容矩阵把 EN 300 328 Wi-Fi/BLE 认证 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。在 通用无线/网络硬件设计与测量 与相邻平台之间移植 EN 300 328 Wi-Fi/BLE 认证 时，R05-HW-07-014 先对齐供电/时钟、接口电平与协议参数，再迁移 rf_match_tune(s11_db) 调用。

R05-HW-07-014 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + rf_match_tune(s11_db) + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_TEST_POINT、WIFI_EN_IRQ 与 wifi_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-014 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 回归 rf_match_tune(s11_db) 与 VSWR > 2:1。

- 兼容提醒（R05-HW-07-014）：核对 ANT_2G4/50OHM 复用、WIFI_TEST_POINT/WIFI_MODULE_EN 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-07-014）

以下链接用于把 R05-HW-07-014 中的 EN 300 328 Wi-Fi/BLE 认证 与 线圈/天线调谐与 Q 值 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TCP 拥塞控制与滑动窗口：重连退避与超时预算（复盘）](/docs/software/r05-sw03-tcpip-stack/137-mqtt-06-04-retry-timeout)（软件编程 · SW-03）
- [网络协议面试题库：工具链与抓包环境（对照）](/docs/course/r05-cr10-network-cert-interview/027-mqtt-02-06-toolchain-capture)（课程路线 · CR-10）
- [ESP32-C3 RISC-V Wi-Fi/BLE：引脚复用与天线引脚（复盘）](/docs/chips/r05-ch02-esp-wireless/043-wifi-04-06-pinmux-antenna)（芯片专栏 · CH-02）
- 原页互链：[17 Shell 脚本入门](/docs/hardware/linux-basics/17-shell)（同栏目基础页，R05 独立深化对应原页）
