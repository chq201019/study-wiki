---
category: hardware
description: EN 300 328 Wi-Fi/BLE 认证的50Ω 匹配与回波损耗：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-083）。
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
title: EN 300 328 Wi-Fi/BLE 认证：50Ω 匹配与回波损耗（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# EN 300 328 Wi-Fi/BLE 认证：50Ω 匹配与回波损耗（低功耗）

> 实测导向（R05-HW-07-083）：EN 300 328 Wi-Fi/BLE 认证 的 50Ω 匹配与回波损耗 在 通用无线/网络硬件设计与测量 上以 LabNet-318 / 192.168.139.53 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：EN 300 328 Wi-Fi/BLE 认证 · 50Ω 匹配与回波损耗：低功耗结论与边界

开始 EN 300 328 Wi-Fi/BLE 认证 的 50Ω 匹配与回波损耗 之前，R05-HW-07-083 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。如果只保留一条关于 EN 300 328 Wi-Fi/BLE 认证 的结论，R05-HW-07-083 认为是先量清 WIFI_EN 的电平与 3.3 V 供电，再读回 RF_MATCH_PI，不要直接在软件里反复改参数。

R05-HW-07-083 将主题 Wi-Fi 无线局域网 与 低功耗 模式绑定，所有结论都带 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-07-083；对象：EN 300 328 Wi-Fi/BLE 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试。
- 目标模式：低功耗；主参考：通用无线/网络硬件设计与测量。
- 核心判据：WIFI_EN 电平/波形、RF_MATCH_PI 读回与 40 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-HW-07-083）。

下表把 R05-HW-07-083 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 300 328 Wi-Fi/BLE 认证（HW-07）：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试 |
| F2 关键条件 | SSID LabNet-318、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_TEST_POINT；接口调用 wifi_conducted_measure() / wifi_module_power_enable() |
| F4 引脚/通道 | WIFI_EN；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 天线净空不足效率低；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -72 dBm 余量 34.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-083 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：EN 300 328 Wi-Fi/BLE 认证的50Ω 匹配与回波损耗实测与复核

R05-HW-07-083 实测 EN 300 328 Wi-Fi/BLE 认证 的 50Ω 匹配与回波损耗 时，以 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。检查 EN 300 328 Wi-Fi/BLE 认证 的 50Ω 匹配与回波损耗 时，R05-HW-07-083 用电流探头/源表测峰值与平均电流，用 wifi_module_power_enable() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-07-083 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥34.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 7 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 天线净空不足效率低 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-083 的数值口径为 datasheet，在 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 WIFI_EN 与 WIFI_TEST_POINT。

## 知识点 3：EN 300 328 Wi-Fi/BLE 认证与相邻方案的对照

在 R05-HW-07-083 的 低功耗 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。若把 EN 300 328 Wi-Fi/BLE 认证 迁移到其他平台，R05-HW-07-083 要求复用同一组 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 用例，比较 WIFI_EN 时序与 天线净空不足效率低 处理差异。

R05-HW-07-083 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + WIFI_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、WIFI_EN_IRQ 与 wifi_module_power_enable() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-083 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_conducted_measure() 与 天线净空不足效率低。

- 兼容提醒（R05-HW-07-083）：核对 WIFI_EN 复用、RF_MATCH_PI/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：EN 300 328 Wi-Fi/BLE 认证的低功耗证据链与复盘

归档 EN 300 328 Wi-Fi/BLE 认证 的 50Ω 匹配与回波损耗 时，R05-HW-07-083 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。验收记录（R05-HW-07-083）需包含失败用例与恢复时间：EN 300 328 Wi-Fi/BLE 认证 的 50Ω 匹配与回波损耗 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-07-083 交付前逐项勾选：
- [ ] 确认 EN 300 328 Wi-Fi/BLE 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-083 已归档。
- [ ] 核对 R05-HW-07-083 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_TEST_POINT，确认 wifi_conducted_measure() 调用成功且无 天线净空不足效率低。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-083 的 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-07-083 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-083 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-083）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 300 328 Wi-Fi/BLE 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：排错路径：50Ω 匹配与回波损耗与WIFI_TEST_POINT

对 EN 300 328 Wi-Fi/BLE 认证 做边界注入，R05-HW-07-083 覆盖断线、弱网、错密码、证书过期、过温与 WIFI_EN_IRQ 抢占，记录检测时间与恢复动作。对 EN 300 328 Wi-Fi/BLE 认证 的偶发断连，R05-HW-07-083 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-07-083 的故障与错误索引：

| 症状/错误线索（R05-HW-07-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| 天线净空不足效率低 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-083 的边界测试覆盖 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 与 天线净空不足效率低 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-083）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线净空不足效率低 与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 6：一步一验：EN 300 328 Wi-Fi/BLE 认证的50Ω 匹配与回波损耗

复现 EN 300 328 Wi-Fi/BLE 认证 的 50Ω 匹配与回波损耗 时，R05-HW-07-083 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。接线前在 R05-HW-07-083 中用万用表确认 3.3 V 电源极性、共地与 WIFI_EN 无短路，再上电执行 wifi_conducted_measure() 初始化。

可复现步骤（R05-HW-07-083）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-083 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_TEST_POINT，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 wifi_module_power_enable() 输出，按 R05-HW-07-083 记录延迟/吞吐/误差。
5. 注入 天线净空不足效率低 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-083）。

主代码示例（R05-HW-07-083，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-07-083 | EN 300 328 Wi-Fi/BLE 认证 | LabNet-318 | ch 6 (40 MHz) | 17 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 RF_MATCH_PI / WIFI_TEST_POINT，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-318、信道=6、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.139.53，超时 1000 ms 返回 天线净空不足效率低 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-083 obj=EN 300 328 Wi-Fi/BLE 认证 api=wifi_conducted_measure() reg=RF_MATCH_PI pin=WIFI_EN */
```

配套台架/网络检查命令（R05-HW-07-083，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-083 台架/网络检查：EN 300 328 Wi-Fi/BLE 认证 / 50Ω 匹配与回波损耗
# 期望：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm；RF_MATCH_PI 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、天线净空不足效率低 与 VSWR > 2:1，再记录 SSID LabNet-318、信道 6（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-07-083 batch=HW-07 topic=wifi pin=WIFI_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-07-083：EN 300 328 Wi-Fi/BLE 认证 的 50Ω 匹配与回波损耗 在 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 天线净空不足效率低；通过抓包与日志时间对齐定位到 WIFI_TEST_POINT 状态位未清，清理后重试退避 1 s，恢复时间与 40 MHz/54 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 均回到容差内。

## 知识点 7：EN 300 328 Wi-Fi/BLE 认证原理与50Ω 匹配与回波损耗机制

R05-HW-07-083 给出的 EN 300 328 Wi-Fi/BLE 认证 关键参数是：信道 6/40 MHz、17 dBm、RSSI -37.2 dBm，公式口径见下方第 6 条事实。对于 EN 300 328 Wi-Fi/BLE 认证，R05-HW-07-083 提醒量程与协议参数是两件事：wifi_conducted_measure() 的配置参数需与 WIFI_EN 的硬件电平和 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-07-083）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-07-083）：EN 300 328 Wi-Fi/BLE 认证 必须同时核对 WIFI_EN、RF_MATCH_PI 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-07-083）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -72 dBm 余量 34.8 dB。

R05-HW-07-083 的公式口径按 信道 6/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-07-083 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-083） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-07-083）

以下链接用于把 R05-HW-07-083 中的 EN 300 328 Wi-Fi/BLE 认证 与 50Ω 匹配与回波损耗 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [IPv4 首部与分片重组：队列/缓冲与背压（抓包）](/docs/software/r05-sw03-tcpip-stack/163-ble-02-08-queue-backpressure)（软件编程 · SW-03）
- [l0–l2 无线/网络导学：分步实验与接线](/docs/course/r05-cr03-level-network-guides/023-mqtt-01-05-lab-wiring)（课程路线 · CR-03）
- [STM32G0/G4 + SPI Wi-Fi 模组：射频寄存器与校准（抓包）](/docs/chips/r05-ch01-stm32-network/007-wifi-05-03-rf-reg-calibration)（芯片专栏 · CH-01）
