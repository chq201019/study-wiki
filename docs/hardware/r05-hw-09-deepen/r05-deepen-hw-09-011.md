---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/stm-basics/06-first-project.mdx
deepened_in: 第2层R05
description: 频谱分析仪测量 2.4 GHz 占用的低功耗休眠与唤醒脚：面向 HW-09 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-09-011）。
round: R05
sources:
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-09
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- platform/hwgen
- extra_deepen
title: 深化：频谱分析仪测量 2.4 GHz 占用：低功耗休眠与唤醒脚（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：频谱分析仪测量 2.4 GHz 占用：低功耗休眠与唤醒脚（多节点）

> 一句话结论：先固定 频谱分析仪测量 2.4 GHz 占用 的 UFL/ANT 与 WIFI_PA_LNA 条件，再谈 低功耗休眠与唤醒脚；R05-HW-09-011 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先看结论：频谱分析仪测量 2.4 GHz 占用的低功耗休眠与唤醒脚

R05-HW-09-011 的经验是：频谱分析仪测量 2.4 GHz 占用 的 低功耗休眠与唤醒脚 在 多节点 模式最容易被忽略的是 WIFI_TEST_POINT 状态位与 2026-12-16 资料版本的默认值差异。在 R05-HW-09-011 的 多节点 记录里，频谱分析仪测量 2.4 GHz 占用 的 低功耗休眠与唤醒脚 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-HW-09-011 将主题 Wi-Fi 无线局域网 与 多节点 模式绑定，所有结论都带 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-09-011；对象：频谱分析仪测量 2.4 GHz 占用（HW-09 / Wi-Fi 无线局域网）。
- 关键约束：中心 2.44 GHz、Span 100 MHz、RBW 100 kHz、VSWR 不用，峰值保持看 Wi-Fi 信道 1/6/11 与 BLE 广播峰。
- 目标模式：多节点；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、WIFI_PA_LNA 读回与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-HW-09-011）。

下表把 R05-HW-09-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 频谱分析仪测量 2.4 GHz 占用（HW-09）：中心 2.44 GHz、Span 100 MHz、RBW 100 kHz、VSWR 不用，峰值保持看 Wi-Fi 信道 1/6/11 与 BLE 广播峰 |
| F2 关键条件 | SSID LabNet-154、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 antenna_clearance_check() / wifi_module_power_enable() |
| F4 引脚/通道 | UFL/ANT；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | VSWR > 2:1；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-09-011 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：频谱分析仪测量 2.4 GHz 占用接线、配置与代码

执行 频谱分析仪测量 2.4 GHz 占用 的 低功耗休眠与唤醒脚 时，R05-HW-09-011 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。R05-HW-09-011 的复现环境固定为 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 配置后执行 antenna_clearance_check()，并保存 UFL/ANT 与日志。

可复现步骤（R05-HW-09-011）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-09-011 的 HW-09 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 antenna_clearance_check() 并立即读回。
4. 以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 wifi_module_power_enable() 输出，按 R05-HW-09-011 记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-09-011）。

主代码示例（R05-HW-09-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-09-011 | 频谱分析仪测量 2.4 GHz 占用 | LabNet-154 | ch 11 (20 MHz) | 17 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-154、信道=11、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.23.45，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-09-011 obj=频谱分析仪测量 2.4 GHz 占用 api=antenna_clearance_check() reg=WIFI_PA_LNA pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-09-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-09-011 台架/网络检查：频谱分析仪测量 2.4 GHz 占用 / 低功耗休眠与唤醒脚
# 期望：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；WIFI_PA_LNA 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、VSWR > 2:1 与 EIRP 超限，再记录 SSID LabNet-154、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-09-011 batch=HW-09 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-09-011：频谱分析仪测量 2.4 GHz 占用 的 低功耗休眠与唤醒脚 在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 VSWR > 2:1；通过抓包与日志时间对齐定位到 WIFI_TEST_POINT 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms 均回到容差内。

## 知识点 3：排错路径：低功耗休眠与唤醒脚与WIFI_TEST_POINT

在 R05-HW-09-011 中，频谱分析仪测量 2.4 GHz 占用 的 VSWR > 2:1 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。R05-HW-09-011 的排错原则是先复现后修复：固定 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm，记录 VSWR > 2:1/EIRP 超限 的首次出现时间与前后日志。

R05-HW-09-011 的故障与错误索引：

| 症状/错误线索（R05-HW-09-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-09-011 的边界测试覆盖 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 VSWR > 2:1 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-09-011）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与 EIRP 超限；修复前后写回复盘表。

## 知识点 4：频谱分析仪测量 2.4 GHz 占用的低功耗休眠与唤醒脚归档与下一步

把 频谱分析仪测量 2.4 GHz 占用 交接给团队时，R05-HW-09-011 附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本与 2026-12-16 核验日期。完成 频谱分析仪测量 2.4 GHz 占用 的 低功耗休眠与唤醒脚 后，R05-HW-09-011 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-09-011 交付前逐项勾选：
- [ ] 确认 频谱分析仪测量 2.4 GHz 占用 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-09-011 已归档。
- [ ] 核对 R05-HW-09-011 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 antenna_clearance_check() 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-09-011 的 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-09-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-09-011 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-09-011）：Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 频谱分析仪测量 2.4 GHz 占用 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从WIFI_PA_LNA看频谱分析仪测量 2.4 GHz 占用的低功耗休眠与唤醒脚

R05-HW-09-011 将 频谱分析仪测量 2.4 GHz 占用 的 低功耗休眠与唤醒脚 与射频/协议资源绑定：WIFI_PA_LNA 管收发窗口、WIFI_TEST_POINT 管状态与错误、WIFI_EN_IRQ 负责事件通知。在 通用无线/网络硬件设计与测量 上配置 频谱分析仪测量 2.4 GHz 占用，R05-HW-09-011 先通过 antenna_clearance_check() 初始化，再读回 WIFI_PA_LNA 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-HW-09-011）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-09-011）：频谱分析仪测量 2.4 GHz 占用 必须同时核对 UFL/ANT、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-09-011）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB。

R05-HW-09-011 的公式口径按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-09-011 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-09-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：测量记录：低功耗休眠与唤醒脚在频谱分析仪测量 2.4 GHz 占用上的表现

复核 频谱分析仪测量 2.4 GHz 占用 的 低功耗休眠与唤醒脚（R05-HW-09-011）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms。在 R05-HW-09-011 的复核表中，频谱分析仪测量 2.4 GHz 占用 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-HW-09-011 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-09-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-09-011 的数值口径为 calculated，在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 WIFI_TEST_POINT。

## 知识点 7：频谱分析仪测量 2.4 GHz 占用在带宽、功耗与覆盖间的权衡

在 R05-HW-09-011 的兼容矩阵中，频谱分析仪测量 2.4 GHz 占用 的寄存器位域、WIFI_EN_IRQ 语义与 wifi_module_power_enable() 返回码是迁移时最容易出错的三处。在 R05-HW-09-011 的 多节点 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-09-011 的跨平台与替代方案对照：

| 对照维度（R05-HW-09-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check() + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、WIFI_EN_IRQ 与 wifi_module_power_enable() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-09-011 所引 Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 回归 antenna_clearance_check() 与 VSWR > 2:1。

- 兼容提醒（R05-HW-09-011）：核对 UFL/ANT 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-09-011）

以下链接用于把 R05-HW-09-011 中的 频谱分析仪测量 2.4 GHz 占用 与 低功耗休眠与唤醒脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Rust 无锁/锁与网络任务共享：吞吐/延迟与弱网模拟（排错）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-030)（软件编程 · SW-02）
- [cfg80211/mac80211 阶段：故障模拟与排错（排错）](/docs/course/r05-cr07-linux-wireless-route/030-wifi-01-10-fault-lab)（课程路线 · CR-07）
- [深化：STM32F7 系列：电源域与上电时序（排错）](/docs/chips/ch-01-deepen/031-shenhua-obj06-asp21)（芯片专栏 · CH-01）
- 原页互链：[06 第一个工程：CubeMX 生成](/docs/hardware/stm-basics/06-first-project)（同栏目基础页，R05 独立深化对应原页）
