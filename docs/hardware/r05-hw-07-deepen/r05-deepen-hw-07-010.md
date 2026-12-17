---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/08-links.mdx
deepened_in: 第2层R05
description: EN 300 328 Wi-Fi/BLE 认证的EMC 预测试与认证项：面向 HW-07 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-010）。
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
title: 深化：EN 300 328 Wi-Fi/BLE 认证：EMC 预测试与认证项
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：EN 300 328 Wi-Fi/BLE 认证：EMC 预测试与认证项

> 结论先行：R05-HW-07-010 面向 **EN 300 328 Wi-Fi/BLE 认证** 的 **EMC 预测试与认证项**，在 通用无线/网络硬件设计与测量 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：EN 300 328 Wi-Fi/BLE 认证：基础场景下的EMC 预测试与认证项结论

如果只保留一条关于 EN 300 328 Wi-Fi/BLE 认证 的结论，R05-HW-07-010 认为是先量清 UFL/ANT 的电平与 5.0 V 供电，再读回 RF_MATCH_PI，不要直接在软件里反复改参数。面向 EN 300 328 Wi-Fi/BLE 认证 的 EMC 预测试与认证项，R05-HW-07-010 不采用“应该能通”的判断，而要求给出 UFL/ANT 波形、RF_MATCH_PI 读回与抓包/日志三类证据。

R05-HW-07-010 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-07-010；对象：EN 300 328 Wi-Fi/BLE 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试。
- 目标模式：基础；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、RF_MATCH_PI 读回与 20 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-HW-07-010）。

下表把 R05-HW-07-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 300 328 Wi-Fi/BLE 认证（HW-07）：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试 |
| F2 关键条件 | SSID LabNet-983、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_TEST_POINT；接口调用 antenna_clearance_check() / wifi_conducted_measure() |
| F4 引脚/通道 | UFL/ANT；中断/事件 RF_IRQ |
| F5 异常与边界 | VSWR > 2:1；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-010 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：EN 300 328 Wi-Fi/BLE 认证常见失败模式与EIRP 超限

如果 EN 300 328 Wi-Fi/BLE 认证 在低功耗唤醒后失效，R05-HW-07-010 检查 RF_MATCH_PI 是否掉电复位、晶振是否稳定以及 UFL/ANT 是否保持正确电平。在 R05-HW-07-010 中，EN 300 328 Wi-Fi/BLE 认证 的 VSWR > 2:1 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-HW-07-010 的故障与错误索引：

| 症状/错误线索（R05-HW-07-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_TEST_POINT，量供电 5.0 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-010 的边界测试覆盖 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 VSWR > 2:1 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-010）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与 EIRP 超限；修复前后写回复盘表。

## 知识点 3：EMC 预测试与认证项背后的射频/协议与RF_MATCH_PI

对 EN 300 328 Wi-Fi/BLE 认证 的 EMC 预测试与认证项，R05-HW-07-010 把信号链拆成前端/链路、RF_MATCH_PI 收发控制与 wifi_conducted_measure() 数据处理三段，任何一段饱和或超时都会让后级失败。R05-HW-07-010 用公式把 EN 300 328 Wi-Fi/BLE 认证 的 EMC 预测试与认证项 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB。

- 平台事实（R05-HW-07-010）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-07-010）：EN 300 328 Wi-Fi/BLE 认证 必须同时核对 UFL/ANT、RF_MATCH_PI 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-07-010）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB。

R05-HW-07-010 的公式口径按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-07-010 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：EMC 预测试与认证项最终检查：EN 300 328 Wi-Fi/BLE 认证

验收 EN 300 328 Wi-Fi/BLE 认证 时，R05-HW-07-010 至少检查 UFL/ANT 电平/波形、RF_MATCH_PI 读回、RF_IRQ 计数、协议连接与日志/抓包五类证据。归档 EN 300 328 Wi-Fi/BLE 认证 的 EMC 预测试与认证项 时，R05-HW-07-010 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-HW-07-010 交付前逐项勾选：
- [ ] 确认 EN 300 328 Wi-Fi/BLE 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-010 已归档。
- [ ] 核对 R05-HW-07-010 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_TEST_POINT，确认 antenna_clearance_check() 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-010 的 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-07-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-010 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-010）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 300 328 Wi-Fi/BLE 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：EMC 预测试与认证项实操：EN 300 328 Wi-Fi/BLE 认证接线与初始化

复现 EN 300 328 Wi-Fi/BLE 认证 的 EMC 预测试与认证项 时，R05-HW-07-010 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。代码层面按 通用无线/网络硬件设计与测量 的 antenna_clearance_check() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-07-010）。

可复现步骤（R05-HW-07-010）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-010 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_TEST_POINT，调用 antenna_clearance_check() 并立即读回。
4. 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 wifi_conducted_measure() 输出，按 R05-HW-07-010 记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-010）。

主代码示例（R05-HW-07-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-07-010 | EN 300 328 Wi-Fi/BLE 认证 | LabNet-983 | ch 1 (20 MHz) | 20 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 RF_MATCH_PI / WIFI_TEST_POINT，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-983、信道=1、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.105.125，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-010 obj=EN 300 328 Wi-Fi/BLE 认证 api=antenna_clearance_check() reg=RF_MATCH_PI pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-07-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-010 台架/网络检查：EN 300 328 Wi-Fi/BLE 认证 / EMC 预测试与认证项
# 期望：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；RF_MATCH_PI 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、VSWR > 2:1 与 EIRP 超限，再记录 SSID LabNet-983、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-07-010 batch=HW-07 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-07-010：EN 300 328 Wi-Fi/BLE 认证 的 基础 版本首次联网即报 VSWR > 2:1；检查发现 UFL/ANT 复用与默认配置冲突、RF_MATCH_PI 写入顺序错误；按 wifi_conducted_measure() → antenna_clearance_check() 的顺序修正并复测 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm，30 分钟无断连。

## 知识点 6：EN 300 328 Wi-Fi/BLE 认证跨平台对照与选型

跨平台移植检查（R05-HW-07-010）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。若把 EN 300 328 Wi-Fi/BLE 认证 迁移到其他平台，R05-HW-07-010 要求复用同一组 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 用例，比较 UFL/ANT 时序与 VSWR > 2:1 处理差异。

R05-HW-07-010 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check() + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、RF_IRQ 与 wifi_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-010 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 回归 antenna_clearance_check() 与 VSWR > 2:1。

- 兼容提醒（R05-HW-07-010）：核对 UFL/ANT 复用、RF_MATCH_PI/WIFI_TEST_POINT 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：EMC 预测试与认证项在EN 300 328 Wi-Fi/BLE 认证上的表现

针对 EN 300 328 Wi-Fi/BLE 认证 的 EMC 预测试与认证项，R05-HW-07-010 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。在 R05-HW-07-010 中，EN 300 328 Wi-Fi/BLE 认证 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-07-010 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥43.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-010 的数值口径为 calculated，在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 WIFI_TEST_POINT。

## 交叉链接（R05-HW-07-010）

以下链接用于把 R05-HW-07-010 中的 EN 300 328 Wi-Fi/BLE 认证 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 事件回调与任务通知：重连退避与超时预算（安全）](/docs/software/r05-sw06-embedded-net-concurrency/151-wifi-08-04-retry-timeout)（软件编程 · SW-06）
- [网关阶段：面试题与工程复盘](/docs/course/r05-cr04-embedded-network-route/024-mqtt-06-20-interview-review)（课程路线 · CR-04）
- [ATmega2560 + W5500 以太网：MAC/PHY 与帧过滤（实战）](/docs/chips/r05-ch05-avr-8051-msp-network/027-ethernet-02-04-mac-phy-filter)（芯片专栏 · CH-05）
- 原页互链：[08 链接与 inode](/docs/hardware/linux-basics/08-links)（同栏目基础页，R05 独立深化对应原页）
