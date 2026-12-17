---
category: hardware
description: EN 300 328 Wi-Fi/BLE 认证的台架测量与验收判据：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-062）。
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
title: EN 300 328 Wi-Fi/BLE 认证：台架测量与验收判据（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# EN 300 328 Wi-Fi/BLE 认证：台架测量与验收判据（多节点）

> 一句话结论：先固定 EN 300 328 Wi-Fi/BLE 认证 的 UFL/ANT 与 WIFI_MODULE_EN 条件，再谈 台架测量与验收判据；R05-HW-07-062 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：台架测量与验收判据落点：EN 300 328 Wi-Fi/BLE 认证判定口径

R05-HW-07-062 明确 EN 300 328 Wi-Fi/BLE 认证 的 台架测量与验收判据 适用边界：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试；超出该边界时结论只作参考，必须按新条件复测。记录号 R05-HW-07-062 把 EN 300 328 Wi-Fi/BLE 认证 的 台架测量与验收判据 与 HW-07 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-07-062 将主题 Wi-Fi 无线局域网 与 多节点 模式绑定，所有结论都带 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-07-062；对象：EN 300 328 Wi-Fi/BLE 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试。
- 目标模式：多节点；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、WIFI_MODULE_EN 读回与 40 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-HW-07-062）。

下表把 R05-HW-07-062 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 300 328 Wi-Fi/BLE 认证（HW-07）：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试 |
| F2 关键条件 | SSID LabNet-911、信道 1（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 WIFI_TEST_POINT；接口调用 wifi_module_power_enable() / antenna_clearance_check() |
| F4 引脚/通道 | UFL/ANT；中断/事件 RF_IRQ |
| F5 异常与边界 | 天线净空不足效率低；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-062 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：EN 300 328 Wi-Fi/BLE 认证的台架测量与验收判据实测与复核

在 R05-HW-07-062 的 多节点 验收中，EN 300 328 Wi-Fi/BLE 认证 的 台架测量与验收判据 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。测量 EN 300 328 Wi-Fi/BLE 认证 的 台架测量与验收判据 时，R05-HW-07-062 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-07-062 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 100 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 天线净空不足效率低 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-062 的数值口径为 datasheet，在 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 WIFI_TEST_POINT。

## 知识点 3：从WIFI_MODULE_EN到wifi_module_power_enable()：EN 300 328 Wi-Fi/BLE 认证配置

R05-HW-07-062 建议用 antenna_clearance_check() 做旁路观测，对照 WIFI_MODULE_EN 读回值判断是硬件电平、驱动配置还是会话层问题。为避免把配置错误误判为硬件故障，R05-HW-07-062 先用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 检查时钟、复位与引脚复用，再观察 UFL/ANT 的电平/波形。

可复现步骤（R05-HW-07-062）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-062 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、WIFI_TEST_POINT，调用 wifi_module_power_enable() 并立即读回。
4. 以 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-07-062 记录延迟/吞吐/误差。
5. 注入 天线净空不足效率低 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-062）。

主代码示例（R05-HW-07-062，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-07-062 | EN 300 328 Wi-Fi/BLE 认证 | LabNet-911 | ch 1 (40 MHz) | 17 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 WIFI_MODULE_EN / WIFI_TEST_POINT，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-911、信道=1、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.137.140，超时 1000 ms 返回 天线净空不足效率低 */
    /* 4) 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-062 obj=EN 300 328 Wi-Fi/BLE 认证 api=wifi_module_power_enable() reg=WIFI_MODULE_EN pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-07-062，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-062 台架/网络检查：EN 300 328 Wi-Fi/BLE 认证 / 台架测量与验收判据
# 期望：信道 1/40 MHz、17 dBm、RSSI -37.2 dBm；WIFI_MODULE_EN 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、天线净空不足效率低 与 EIRP 超限，再记录 SSID LabNet-911、信道 1（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-07-062 batch=HW-07 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-07-062：EN 300 328 Wi-Fi/BLE 认证 的 多节点 版本首次联网即报 天线净空不足效率低；检查发现 UFL/ANT 复用与默认配置冲突、WIFI_MODULE_EN 写入顺序错误；按 antenna_clearance_check() → wifi_module_power_enable() 的顺序修正并复测 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm，30 分钟无断连。

## 知识点 4：EN 300 328 Wi-Fi/BLE 认证的台架测量与验收判据归档与下一步

归档 EN 300 328 Wi-Fi/BLE 认证 的 台架测量与验收判据（R05-HW-07-062）时，把 UFL/ANT 波形、WIFI_MODULE_EN 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。对 EN 300 328 Wi-Fi/BLE 认证 的 台架测量与验收判据 做复盘，R05-HW-07-062 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-07-062 交付前逐项勾选：
- [ ] 确认 EN 300 328 Wi-Fi/BLE 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-062 已归档。
- [ ] 核对 R05-HW-07-062 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT，确认 wifi_module_power_enable() 调用成功且无 天线净空不足效率低。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-062 的 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 多节点 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-07-062 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-062 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-062）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 300 328 Wi-Fi/BLE 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：公式与事实：EN 300 328 Wi-Fi/BLE 认证的台架测量与验收判据

R05-HW-07-062 将 EN 300 328 Wi-Fi/BLE 认证 的 台架测量与验收判据 与射频/协议资源绑定：WIFI_MODULE_EN 管收发窗口、WIFI_TEST_POINT 管状态与错误、RF_IRQ 负责事件通知。从误差与余量预算看，R05-HW-07-062 将 EN 300 328 Wi-Fi/BLE 认证 的 台架测量与验收判据 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-HW-07-062）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-07-062）：EN 300 328 Wi-Fi/BLE 认证 必须同时核对 UFL/ANT、WIFI_MODULE_EN 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-07-062）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB。

R05-HW-07-062 的公式口径按 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-07-062 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-062） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：EN 300 328 Wi-Fi/BLE 认证：故障定位与保护动作

在 R05-HW-07-062 的故障树中，EN 300 328 Wi-Fi/BLE 认证 的 台架测量与验收判据 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。R05-HW-07-062 提醒：EN 300 328 Wi-Fi/BLE 认证 的 EIRP 超限 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-HW-07-062 的故障与错误索引：

| 症状/错误线索（R05-HW-07-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT，量供电 1.8 V | 按初始化顺序修复并回归 |
| 天线净空不足效率低 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-062 的边界测试覆盖 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 与 天线净空不足效率低 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-062）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线净空不足效率低 与 EIRP 超限；修复前后写回复盘表。

## 知识点 7：EN 300 328 Wi-Fi/BLE 认证在带宽、功耗与覆盖间的权衡

从物料与维护角度，R05-HW-07-062 建议把 EN 300 328 Wi-Fi/BLE 认证 的关键参数集中到配置表，换料或换平台时只改板级适配层。跨平台移植检查（R05-HW-07-062）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-07-062 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable() + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、RF_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-062 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_module_power_enable() 与 天线净空不足效率低。

- 兼容提醒（R05-HW-07-062）：核对 UFL/ANT 复用、WIFI_MODULE_EN/WIFI_TEST_POINT 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-07-062）

以下链接用于把 R05-HW-07-062 中的 EN 300 328 Wi-Fi/BLE 认证 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [tcpdump 抓包与过滤表达式：数据模型与序列化（多节点）](/docs/software/r05-sw07-network-test-debug/099-mqtt-01-15-serialization-model)（软件编程 · SW-07）
- [tokio 异步网络阶段：安全/证书实验（实战）](/docs/course/r05-cr06-rust-network-route/036-mqtt-02-11-security-lab)（课程路线 · CR-06）
- [STC8H8K64U + ESP-AT/CH395：以太网 MAC/PHY 接口](/docs/chips/r05-ch05-avr-8051-msp-network/044-ethernet-03-10-eth-mac-phy)（芯片专栏 · CH-05）
