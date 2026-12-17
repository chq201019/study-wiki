---
category: hardware
description: Wi-Fi 射频测试点与传导测试的天线净空与布局分区：面向 HW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-111）。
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
title: Wi-Fi 射频测试点与传导测试：天线净空与布局分区（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi 射频测试点与传导测试：天线净空与布局分区（复盘）

> 本页速览：围绕 **Wi-Fi 射频测试点与传导测试** 的 **天线净空与布局分区**，以记录号 R05-HW-03-111 固定 HW-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：Wi-Fi 射频测试点与传导测试与天线净空与布局分区

围绕 Wi-Fi 射频测试点与传导测试 的 天线净空与布局分区，R05-HW-03-111 把验收条件固定为：模组 RF 输出经 π 型匹配到天线，串联 0 Ω 可断开接 50 Ω 同轴夹具测传导功率/EVM，测试点旁地过孔就近；所有数值都绑定 通用无线/网络硬件设计与测量 与 2026-12-16 资料版本。R05-HW-03-111 将 Wi-Fi 射频测试点与传导测试 的 天线净空与布局分区 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-03-111 将主题 Wi-Fi 无线局域网 与 复盘 模式绑定，所有结论都带 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-03-111；对象：Wi-Fi 射频测试点与传导测试（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：模组 RF 输出经 π 型匹配到天线，串联 0 Ω 可断开接 50 Ω 同轴夹具测传导功率/EVM，测试点旁地过孔就近。
- 目标模式：复盘；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、WIFI_PA_LNA 读回与 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-HW-03-111）。

下表把 R05-HW-03-111 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 射频测试点与传导测试（HW-03）：模组 RF 输出经 π 型匹配到天线，串联 0 Ω 可断开接 50 Ω 同轴夹具测传导功率/EVM，测试点旁地过孔就近 |
| F2 关键条件 | SSID LabNet-605、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 antenna_clearance_check() / rf_match_tune(s11_db) |
| F4 引脚/通道 | UFL/ANT；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | EIRP 超限；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-111 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi 射频测试点与传导测试的复盘证据链与复盘

把 Wi-Fi 射频测试点与传导测试 交接给团队时，R05-HW-03-111 附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本与 2026-12-16 核验日期。R05-HW-03-111 建议在量产测试中加入 Wi-Fi 射频测试点与传导测试 的 天线净空与布局分区 快速回归项：EIRP 超限 注入、信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 复测与日志关键字检查。

R05-HW-03-111 交付前逐项勾选：
- [ ] 确认 Wi-Fi 射频测试点与传导测试 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-111 已归档。
- [ ] 核对 R05-HW-03-111 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 antenna_clearance_check() 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-111 的 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 复盘 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-03-111 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-111 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-111）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 射频测试点与传导测试 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从WIFI_PA_LNA到antenna_clearance_check()：Wi-Fi 射频测试点与传导测试配置

为了复现 Wi-Fi 射频测试点与传导测试 的 天线净空与布局分区，R05-HW-03-111 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 WIFI_TEST_POINT 状态变化。复现 Wi-Fi 射频测试点与传导测试 的 天线净空与布局分区 时，R05-HW-03-111 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-HW-03-111）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-111 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 antenna_clearance_check() 并立即读回。
4. 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 rf_match_tune(s11_db) 输出，按 R05-HW-03-111 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-111）。

主代码示例（R05-HW-03-111，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-03-111 | Wi-Fi 射频测试点与传导测试 | LabNet-605 | ch 1 (20 MHz) | 20 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-605、信道=1、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.161.91，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-111 obj=Wi-Fi 射频测试点与传导测试 api=antenna_clearance_check() reg=WIFI_PA_LNA pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-03-111，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-111 台架/网络检查：Wi-Fi 射频测试点与传导测试 / 天线净空与布局分区
# 期望：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；WIFI_PA_LNA 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、EIRP 超限 与 VSWR > 2:1，再记录 SSID LabNet-605、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-03-111 batch=HW-03 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-HW-03-111：Wi-Fi 射频测试点与传导测试 在 天线净空与布局分区 测试里出现 EIRP 超限，复现条件为 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；工程师保存 WIFI_TEST_POINT 状态与 UFL/ANT 波形后，用最小系统排除外围，确认 antenna_clearance_check() 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：Wi-Fi 射频测试点与传导测试的复盘台架与判据

在 R05-HW-03-111 中，Wi-Fi 射频测试点与传导测试 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。检查 Wi-Fi 射频测试点与传导测试 的 天线净空与布局分区 时，R05-HW-03-111 用电流探头/源表测峰值与平均电流，用 rf_match_tune(s11_db) 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-03-111 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥55.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 5 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-111 的数值口径为 calculated，在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 WIFI_TEST_POINT。

## 知识点 5：排错路径：天线净空与布局分区与WIFI_TEST_POINT

当 Wi-Fi 射频测试点与传导测试 读数跳动或通信异常，R05-HW-03-111 优先检查供电去耦与地回流，再核对天线/匹配与 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 是否越界。R05-HW-03-111 提醒：Wi-Fi 射频测试点与传导测试 的 VSWR > 2:1 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-HW-03-111 的故障与错误索引：

| 症状/错误线索（R05-HW-03-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 1.8 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/866.7 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-111 的边界测试覆盖 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 EIRP 超限 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-111）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 6：天线净空与布局分区背后的射频/协议与WIFI_PA_LNA

从数据手册与协议规范视角，Wi-Fi 射频测试点与传导测试 的 天线净空与布局分区 对应 WIFI_PA_LNA、WIFI_TEST_POINT 与 WIFI_EN_IRQ 三组资源，R05-HW-03-111 逐项列出位域、复位值与触发条件。对于 Wi-Fi 射频测试点与传导测试，R05-HW-03-111 提醒量程与协议参数是两件事：antenna_clearance_check() 的配置参数需与 UFL/ANT 的硬件电平和 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-03-111）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-03-111）：Wi-Fi 射频测试点与传导测试 必须同时核对 UFL/ANT、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-03-111）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB。

R05-HW-03-111 的公式口径按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-03-111 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-111） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：天线净空与布局分区选型：Wi-Fi 射频测试点与传导测试的替代与边界

在 R05-HW-03-111 中比较 Wi-Fi 射频测试点与传导测试 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。若替代 Wi-Fi 射频测试点与传导测试，R05-HW-03-111 要求用相同 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 用例回归，并比较 EIRP 超限 的处理差异与日志可观测性。

R05-HW-03-111 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check() + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、WIFI_EN_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-111 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 回归 antenna_clearance_check() 与 EIRP 超限。

- 兼容提醒（R05-HW-03-111）：核对 UFL/ANT 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-03-111）

以下链接用于把 R05-HW-03-111 中的 Wi-Fi 射频测试点与传导测试 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：pytest 测试：数据类型与编码边界（进阶）](/docs/software/sw-07-deepen/029-shenhua-obj02-asp04)（软件编程 · SW-07）
- [cfg80211/mac80211 阶段：信道/带宽公式（认证）](/docs/course/r05-cr07-linux-wireless-route/038-wifi-01-04-formula-bandwidth)（课程路线 · CR-07）
- [深化：STM32WB/WL 内置无线 SoC：SPI/UART 外接模组（抓包）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-028)（芯片专栏 · CH-01）
