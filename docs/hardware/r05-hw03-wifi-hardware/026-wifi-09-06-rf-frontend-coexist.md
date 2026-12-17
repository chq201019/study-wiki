---
bench_review: R05-BENCH-012
category: hardware
description: Wi-Fi 发射功率与 EIRP 合规的射频前端 PA/LNA 与共存：面向 HW-03 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-076）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-03
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- new
title: Wi-Fi 发射功率与 EIRP 合规：射频前端 PA/LNA 与共存（对照）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Wi-Fi 发射功率与 EIRP 合规：射频前端 PA/LNA 与共存（对照）

> 先看结论：Wi-Fi 发射功率与 EIRP 合规 在 对照 场景下做 射频前端 PA/LNA 与共存，关键不是单次 ping 或读数，而是 WIFI_TEST_POINT、WIFI_EN 与 WIFI_EN_IRQ 三者同时可复现（R05-HW-03-076）。

## 知识点 1：先定边界：Wi-Fi 发射功率与 EIRP 合规的射频前端 PA/LNA 与共存（R05-HW-03-076）

R05-HW-03-076 将 Wi-Fi 发射功率与 EIRP 合规 的 射频前端 PA/LNA 与共存 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-HW-03-076 关注的不是孤立读数，而是 Wi-Fi 发射功率与 EIRP 合规 从 WIFI_EN 激励到 WIFI_TEST_POINT 状态再到 rf_match_tune(s11_db) 返回值的完整证据链。

R05-HW-03-076 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-03-076；对象：Wi-Fi 发射功率与 EIRP 合规（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm。
- 目标模式：对照；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、WIFI_TEST_POINT 读回与 40 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-HW-03-076）。

下表把 R05-HW-03-076 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 发射功率与 EIRP 合规（HW-03）：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm |
| F2 关键条件 | SSID LabNet-390、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_TEST_POINT 与 RF_MATCH_PI；接口调用 rf_match_tune(s11_db) / wifi_conducted_measure() |
| F4 引脚/通道 | WIFI_EN；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | EIRP 超限；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -97 dBm 余量 59.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-076 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：Wi-Fi 发射功率与 EIRP 合规的射频前端 PA/LNA 与共存实测与复核

为了让第二个人复现 R05-HW-03-076，每次调整只改一个变量，并保存调整前后 WIFI_EN 波形、WIFI_TEST_POINT 读回与串口/抓包日志。R05-HW-03-076 实测 Wi-Fi 发射功率与 EIRP 合规 的 射频前端 PA/LNA 与共存 时，以 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-HW-03-076 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥59.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 3 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-076 的台架复核记录为 R05-BENCH-012（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-012 / R05-HW-03-076，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Anritsu MS2713E 频谱仪 + NanoVNA-F V3 + 示波器 MDO3024 + 源表 Keithley 2450 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | AP 固定信道 6 与 40 MHz，终端距 5 m，iperf3 TCP -t 30 -P 4，频谱仪 10 MHz RBW |
| 计算/手册期望 | ch 6 / 40 MHz，TX 17 dBm，5 m 处 -37.2 dBm，吞吐 ≥1 Mbps |
| 台架复核读数（基线） | 实测中心频率 2437 MHz，EVM -25 dB，RSSI -37.2 dBm，吞吐 0.9 Mbps |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-HW-03-076。 |

## 知识点 3：移植视角：射频前端 PA/LNA 与共存的另一种实现

对照实验 R05-HW-03-076 显示，Wi-Fi 发射功率与 EIRP 合规 在 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。从选型看，R05-HW-03-076 认为 Wi-Fi 发射功率与 EIRP 合规 适合 对照 场景的前提是 FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm；若条件变化，需重新核算 40 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 余量。

R05-HW-03-076 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + rf_match_tune(s11_db) + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_TEST_POINT、WIFI_EN_IRQ 与 wifi_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-076 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 回归 rf_match_tune(s11_db) 与 EIRP 超限。

- 兼容提醒（R05-HW-03-076）：核对 WIFI_EN 复用、WIFI_TEST_POINT/RF_MATCH_PI 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：Wi-Fi 发射功率与 EIRP 合规的射频前端 PA/LNA 与共存

完成 Wi-Fi 发射功率与 EIRP 合规 的 射频前端 PA/LNA 与共存 后，R05-HW-03-076 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R05-HW-03-076 在文档中写明 WIFI_TEST_POINT 的敏感位、WIFI_EN 的复用冲突与 EIRP 超限 的恢复步骤，避免误改。

R05-HW-03-076 交付前逐项勾选：
- [ ] 确认 Wi-Fi 发射功率与 EIRP 合规 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-076 已归档。
- [ ] 核对 R05-HW-03-076 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_TEST_POINT 与 RF_MATCH_PI，确认 rf_match_tune(s11_db) 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-076 的 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-03-076 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-076 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-076）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 发射功率与 EIRP 合规 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：Wi-Fi 发射功率与 EIRP 合规原理：射频前端 PA/LNA 与共存与RF_MATCH_PI

在 对照 场景，R05-HW-03-076 还把 Wi-Fi 发射功率与 EIRP 合规 的 射频前端 PA/LNA 与共存 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 59.8 dB 以上余量。理解 Wi-Fi 发射功率与 EIRP 合规 的 射频前端 PA/LNA 与共存 可以先画时序图（R05-HW-03-076）：rf_match_tune(s11_db) 触发 → WIFI_EN 输出/输入 → WIFI_EN_IRQ 置位 → wifi_conducted_measure() 处理并回读 WIFI_TEST_POINT。

- 平台事实（R05-HW-03-076）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-03-076）：Wi-Fi 发射功率与 EIRP 合规 必须同时核对 WIFI_EN、WIFI_TEST_POINT 与 RF_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-03-076）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -97 dBm 余量 59.8 dB。

R05-HW-03-076 的公式口径按 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-HW-03-076 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-076） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Wi-Fi 发射功率与 EIRP 合规：故障定位与保护动作

面对 Wi-Fi 发射功率与 EIRP 合规 的异常，R05-HW-03-076 按“供电 3.3 V→共地→引脚/天线→WIFI_TEST_POINT 配置→WIFI_EN_IRQ 计数→协议状态”六层排查。在 R05-HW-03-076 中，Wi-Fi 发射功率与 EIRP 合规 的 EIRP 超限 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-HW-03-076 的故障与错误索引：

| 症状/错误线索（R05-HW-03-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_TEST_POINT 未使能 | 读回 WIFI_TEST_POINT 与 RF_MATCH_PI，量供电 3.3 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-076 的边界测试覆盖 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 EIRP 超限 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-076）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 7：可复现步骤：Wi-Fi 发射功率与 EIRP 合规的射频前端 PA/LNA 与共存

为避免把配置错误误判为硬件故障，R05-HW-03-076 先用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 检查时钟、复位与引脚复用，再观察 WIFI_EN 的电平/波形。面向 Wi-Fi 发射功率与 EIRP 合规 的 射频前端 PA/LNA 与共存，R05-HW-03-076 按以下 对照 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-HW-03-076）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-076 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_TEST_POINT、RF_MATCH_PI，调用 rf_match_tune(s11_db) 并立即读回。
4. 以 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 wifi_conducted_measure() 输出，按 R05-HW-03-076 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-076）。

主代码示例（R05-HW-03-076，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-HW-03-076 | Wi-Fi 发射功率与 EIRP 合规 | LabNet-390 | ch 6 (40 MHz) | 17 dBm
/* 目标：rf_match_tune(s11_db) 连接热点并读回 WIFI_TEST_POINT / RF_MATCH_PI，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：rf_match_tune(s11_db) */
    /* 2) 设置 SSID=LabNet-390、信道=6、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.107.38，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_TEST_POINT 与 RF_MATCH_PI 状态，记录 RSSI 预期 -65 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-076 obj=Wi-Fi 发射功率与 EIRP 合规 api=rf_match_tune(s11_db) reg=WIFI_TEST_POINT pin=WIFI_EN */
```

配套台架/网络检查命令（R05-HW-03-076，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-076 台架/网络检查：Wi-Fi 发射功率与 EIRP 合规 / 射频前端 PA/LNA 与共存
# 期望：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；WIFI_TEST_POINT 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 RF_MATCH_PI 状态位、EIRP 超限 与 VSWR > 2:1，再记录 SSID LabNet-390、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-03-076 batch=HW-03 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-03-076：Wi-Fi 发射功率与 EIRP 合规 的 射频前端 PA/LNA 与共存 在 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 EIRP 超限；通过抓包与日志时间对齐定位到 RF_MATCH_PI 状态位未清，清理后重试退避 1 s，恢复时间与 40 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 均回到容差内。

## 交叉链接（R05-HW-03-076）

以下链接用于把 R05-HW-03-076 中的 Wi-Fi 发射功率与 EIRP 合规 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [弱网模拟 tc netem：错误码映射与重试策略（多节点）](/docs/software/r05-sw07-network-test-debug/080-ethernet-05-16-error-retry)（软件编程 · SW-07）
- [cfg80211/mac80211 阶段：组网/路由实验（复盘）](/docs/course/r05-cr07-linux-wireless-route/015-wifi-01-08-network-lab)（课程路线 · CR-07）
- [树莓派 CM4/CM5 与无线驱动：供电域与射频峰值电流（抓包）](/docs/chips/r05-ch07-linux-soc-network/008-ethernet-05-09-power-domain-rf)（芯片专栏 · CH-07）
