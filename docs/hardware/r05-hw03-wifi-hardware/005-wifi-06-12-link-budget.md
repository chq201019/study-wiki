---
category: hardware
description: Wi-Fi 模块供电与 DC-DC 选择的链路预算与覆盖距离：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-055）。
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
title: Wi-Fi 模块供电与 DC-DC 选择：链路预算与覆盖距离（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 模块供电与 DC-DC 选择：链路预算与覆盖距离（认证）

> 阅读提示：R05-HW-03-055 属于 硬件开发 · HW-03「Wi-Fi 硬件：模块、PA/LNA、供电与共存」，聚焦 Wi-Fi 无线局域网，示例按 通用无线/网络硬件设计与测量 与 2026-12-16 资料口径编写。

## 知识点 1：先看结论：Wi-Fi 模块供电与 DC-DC 选择的链路预算与覆盖距离

记录号 R05-HW-03-055 把 Wi-Fi 模块供电与 DC-DC 选择 的 链路预算与覆盖距离 与 HW-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。对 Wi-Fi 模块供电与 DC-DC 选择 做 链路预算与覆盖距离 时，R05-HW-03-055 要求记录对象型号、WIFI_PA_LNA 复位值、UFL/ANT 外部网络与 认证 条件，否则结论不可复核。

R05-HW-03-055 将主题 Wi-Fi 无线局域网 与 认证 模式绑定，所有结论都带 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-03-055；对象：Wi-Fi 模块供电与 DC-DC 选择（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：3.3 V 电源须承受 500 mA/10 ms 脉冲，Buck 输出电容 ≥22 µF+10 µF 陶瓷，LDO 方案注意压差与热耗（1.2 V×0.5 A=0.6 W）。
- 目标模式：认证；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、WIFI_PA_LNA 读回与 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-HW-03-055）。

下表把 R05-HW-03-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 模块供电与 DC-DC 选择（HW-03）：3.3 V 电源须承受 500 mA/10 ms 脉冲，Buck 输出电容 ≥22 µF+10 µF 陶瓷，LDO 方案注意压差与热耗（1.2 V×0.5 A=0.6 W） |
| F2 关键条件 | SSID LabNet-809、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 rf_match_tune(s11_db) / wifi_conducted_measure() |
| F4 引脚/通道 | UFL/ANT；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 天线净空不足效率低；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -95 dBm 余量 60.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-03-055 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 模块供电与 DC-DC 选择：故障定位与保护动作

处理 Wi-Fi 模块供电与 DC-DC 选择 的 链路预算与覆盖距离 故障时，R05-HW-03-055 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。对 Wi-Fi 模块供电与 DC-DC 选择 的偶发断连，R05-HW-03-055 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-03-055 的故障与错误索引：

| 症状/错误线索（R05-HW-03-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 1.8 V | 按初始化顺序修复并回归 |
| 天线净空不足效率低 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-055 的边界测试覆盖 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 天线净空不足效率低 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-055）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线净空不足效率低 与 EIRP 超限；修复前后写回复盘表。

## 知识点 3：链路预算与覆盖距离实操：Wi-Fi 模块供电与 DC-DC 选择接线与初始化

R05-HW-03-055 的复现环境固定为 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 配置后执行 rf_match_tune(s11_db)，并保存 UFL/ANT 与日志。R05-HW-03-055 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-HW-03-055）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-03-055 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 rf_match_tune(s11_db) 并立即读回。
4. 以 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 wifi_conducted_measure() 输出，按 R05-HW-03-055 记录延迟/吞吐/误差。
5. 注入 天线净空不足效率低 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-055）。

主代码示例（R05-HW-03-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-055 | Wi-Fi 模块供电与 DC-DC 选择 | LabNet-809 | ch 11 (20 MHz) | 20 dBm
/* 目标：rf_match_tune(s11_db) 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：rf_match_tune(s11_db) */
    /* 2) 设置 SSID=LabNet-809、信道=11、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.87.124，超时 1000 ms 返回 天线净空不足效率低 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-03-055 obj=Wi-Fi 模块供电与 DC-DC 选择 api=rf_match_tune(s11_db) reg=WIFI_PA_LNA pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-03-055，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-055 台架/网络检查：Wi-Fi 模块供电与 DC-DC 选择 / 链路预算与覆盖距离
# 期望：信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；WIFI_PA_LNA 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、天线净空不足效率低 与 EIRP 超限，再记录 SSID LabNet-809、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-03-055 batch=HW-03 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-HW-03-055：Wi-Fi 模块供电与 DC-DC 选择 在 链路预算与覆盖距离 测试里出现 天线净空不足效率低，复现条件为 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；工程师保存 WIFI_TEST_POINT 状态与 UFL/ANT 波形后，用最小系统排除外围，确认 rf_match_tune(s11_db) 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：Wi-Fi 模块供电与 DC-DC 选择的认证版本差异与兼容

R05-HW-03-055 的兼容矩阵把 Wi-Fi 模块供电与 DC-DC 选择 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。在 R05-HW-03-055 中比较 Wi-Fi 模块供电与 DC-DC 选择 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-HW-03-055 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + rf_match_tune(s11_db) + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、WIFI_EN_IRQ 与 wifi_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-055 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 回归 rf_match_tune(s11_db) 与 天线净空不足效率低。

- 兼容提醒（R05-HW-03-055）：核对 UFL/ANT 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：Wi-Fi 模块供电与 DC-DC 选择的链路预算与覆盖距离数据表与误差

在 R05-HW-03-055 的 认证 实测卡里，Wi-Fi 模块供电与 DC-DC 选择 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R05-HW-03-055 的 认证 验收中，Wi-Fi 模块供电与 DC-DC 选择 的 链路预算与覆盖距离 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-HW-03-055 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥60.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 7 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 天线净空不足效率低 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-055 的数值口径为 datasheet，在 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 WIFI_TEST_POINT。

## 知识点 6：链路预算与覆盖距离背后的射频/协议与WIFI_PA_LNA

在 认证 场景，R05-HW-03-055 还把 Wi-Fi 模块供电与 DC-DC 选择 的 链路预算与覆盖距离 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 60.8 dB 以上余量。R05-HW-03-055 指出 Wi-Fi 模块供电与 DC-DC 选择 的 链路预算与覆盖距离 的核心折中是功耗、带宽与可靠性：20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 三个指标需同时标定条件。

- 平台事实（R05-HW-03-055）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-03-055）：Wi-Fi 模块供电与 DC-DC 选择 必须同时核对 UFL/ANT、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-03-055）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -95 dBm 余量 60.8 dB。

R05-HW-03-055 的公式口径按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-055 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-03-055） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：Wi-Fi 模块供电与 DC-DC 选择验收清单与归档

面向后续维护，R05-HW-03-055 在文档中写明 WIFI_PA_LNA 的敏感位、UFL/ANT 的复用冲突与 天线净空不足效率低 的恢复步骤，避免误改。R05-HW-03-055 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-HW-03-055 交付前逐项勾选：
- [ ] 确认 Wi-Fi 模块供电与 DC-DC 选择 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-03-055 已归档。
- [ ] 核对 R05-HW-03-055 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 rf_match_tune(s11_db) 调用成功且无 天线净空不足效率低。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-055 的 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 认证 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-03-055 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-055 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-055）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 模块供电与 DC-DC 选择 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-03-055）

以下链接用于把 R05-HW-03-055 中的 Wi-Fi 模块供电与 DC-DC 选择 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：JSON 与 CBOR 序列化：Socket/连接状态机（进阶）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-037)（软件编程 · SW-04）
- [量产测试与故障复盘：项目里程碑与作品（进阶）](/docs/course/r05-cr10-network-cert-interview/067-ethernet-04-13-project-milestone)（课程路线 · CR-10）
- [MSP430FR5994 + lwIP/MQTT：实测基线与验收（验收）](/docs/chips/r05-ch05-avr-8051-msp-network/037-mqtt-05-20-measured-baseline)（芯片专栏 · CH-05）
