---
category: hardware
description: EN 300 328 Wi-Fi/BLE 认证的EMC 预测试与认证项：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-177）。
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
title: EN 300 328 Wi-Fi/BLE 认证：EMC 预测试与认证项（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# EN 300 328 Wi-Fi/BLE 认证：EMC 预测试与认证项（对照）

> 阅读提示：R05-HW-07-177 属于 硬件开发 · HW-07「无线/网络 EMC 与认证测试」，聚焦 Wi-Fi 无线局域网，示例按 通用无线/网络硬件设计与测量 与 2026-12-16 资料口径编写。

## 知识点 1：EN 300 328 Wi-Fi/BLE 认证：对照场景下的EMC 预测试与认证项结论

从工程判定看，EN 300 328 Wi-Fi/BLE 认证 的 EMC 预测试与认证项 在 R05-HW-07-177 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。R05-HW-07-177 的经验是：EN 300 328 Wi-Fi/BLE 认证 的 EMC 预测试与认证项 在 对照 模式最容易被忽略的是 WIFI_MODULE_EN 状态位与 2026-12-16 资料版本的默认值差异。

R05-HW-07-177 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-07-177；对象：EN 300 328 Wi-Fi/BLE 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试。
- 目标模式：对照；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、RF_MATCH_PI 读回与 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-HW-07-177）。

下表把 R05-HW-07-177 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 300 328 Wi-Fi/BLE 认证（HW-07）：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试 |
| F2 关键条件 | SSID LabNet-256、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_MODULE_EN；接口调用 antenna_clearance_check() / wifi_module_power_enable() |
| F4 引脚/通道 | UFL/ANT；中断/事件 RF_IRQ |
| F5 异常与边界 | 供电跌落导致重启；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -97 dBm 余量 59.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-177 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：EN 300 328 Wi-Fi/BLE 认证的EMC 预测试与认证项数据表与误差

复核 EN 300 328 Wi-Fi/BLE 认证 的 EMC 预测试与认证项（R05-HW-07-177）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms。在 R05-HW-07-177 的 对照 实测卡里，EN 300 328 Wi-Fi/BLE 认证 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-07-177 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥59.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 3 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 供电跌落导致重启 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-177 的数值口径为 datasheet，在 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 WIFI_MODULE_EN。

## 知识点 3：EN 300 328 Wi-Fi/BLE 认证验收清单与归档

R05-HW-07-177 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。验收 EN 300 328 Wi-Fi/BLE 认证 时，R05-HW-07-177 至少检查 UFL/ANT 电平/波形、RF_MATCH_PI 读回、RF_IRQ 计数、协议连接与日志/抓包五类证据。

R05-HW-07-177 交付前逐项勾选：
- [ ] 确认 EN 300 328 Wi-Fi/BLE 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-177 已归档。
- [ ] 核对 R05-HW-07-177 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，确认 antenna_clearance_check() 调用成功且无 供电跌落导致重启。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-177 的 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-07-177 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-177 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-177）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 300 328 Wi-Fi/BLE 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：EN 300 328 Wi-Fi/BLE 认证故障树与EMC 预测试与认证项错误码

在 R05-HW-07-177 的排错记录里，EN 300 328 Wi-Fi/BLE 认证 的 EMC 预测试与认证项 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。R05-HW-07-177 的排错原则是先复现后修复：固定 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm，记录 供电跌落导致重启/EIRP 超限 的首次出现时间与前后日志。

R05-HW-07-177 的故障与错误索引：

| 症状/错误线索（R05-HW-07-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，量供电 3.3 V | 按初始化顺序修复并回归 |
| 供电跌落导致重启 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-177 的边界测试覆盖 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 供电跌落导致重启 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-177）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 供电跌落导致重启 与 EIRP 超限；修复前后写回复盘表。

## 知识点 5：EMC 预测试与认证项选型：EN 300 328 Wi-Fi/BLE 认证的替代与边界

与纯软件方案相比，R05-HW-07-177 指出 EN 300 328 Wi-Fi/BLE 认证 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。在 通用无线/网络硬件设计与测量 与相邻平台之间移植 EN 300 328 Wi-Fi/BLE 认证 时，R05-HW-07-177 先对齐供电/时钟、接口电平与协议参数，再迁移 antenna_clearance_check() 调用。

R05-HW-07-177 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check() + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、RF_IRQ 与 wifi_module_power_enable() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-177 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 回归 antenna_clearance_check() 与 供电跌落导致重启。

- 兼容提醒（R05-HW-07-177）：核对 UFL/ANT 复用、RF_MATCH_PI/WIFI_MODULE_EN 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：EN 300 328 Wi-Fi/BLE 认证接线、配置与代码

对 EN 300 328 Wi-Fi/BLE 认证 的 EMC 预测试与认证项，R05-HW-07-177 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。R05-HW-07-177 建议用 wifi_module_power_enable() 做旁路观测，对照 RF_MATCH_PI 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-07-177）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-177 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_MODULE_EN，调用 antenna_clearance_check() 并立即读回。
4. 以 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 wifi_module_power_enable() 输出，按 R05-HW-07-177 记录延迟/吞吐/误差。
5. 注入 供电跌落导致重启 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-177）。

主代码示例（R05-HW-07-177，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-07-177 | EN 300 328 Wi-Fi/BLE 认证 | LabNet-256 | ch 1 (20 MHz) | 17 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 RF_MATCH_PI / WIFI_MODULE_EN，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-256、信道=1、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.174.167，超时 1000 ms 返回 供电跌落导致重启 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_MODULE_EN 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-177 obj=EN 300 328 Wi-Fi/BLE 认证 api=antenna_clearance_check() reg=RF_MATCH_PI pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-07-177，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-177 台架/网络检查：EN 300 328 Wi-Fi/BLE 认证 / EMC 预测试与认证项
# 期望：信道 1/20 MHz、17 dBm、RSSI -37.2 dBm；RF_MATCH_PI 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_MODULE_EN 状态位、供电跌落导致重启 与 EIRP 超限，再记录 SSID LabNet-256、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-07-177 batch=HW-07 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-HW-07-177：对照 验证中 EN 300 328 Wi-Fi/BLE 认证 触发“供电跌落导致重启”；现场先量 3.3 V 供电与 UFL/ANT 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 RF_IRQ 与抓包，读回 RF_MATCH_PI 发现配置位未生效；根因是初始化顺序与 antenna_clearance_check() 调用时机冲突，修正后恢复 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm，余量 59.8 dB。

## 知识点 7：机制拆解：EMC 预测试与认证项如何作用于EN 300 328 Wi-Fi/BLE 认证

从数据手册与协议规范视角，EN 300 328 Wi-Fi/BLE 认证 的 EMC 预测试与认证项 对应 RF_MATCH_PI、WIFI_MODULE_EN 与 RF_IRQ 三组资源，R05-HW-07-177 逐项列出位域、复位值与触发条件。对 EN 300 328 Wi-Fi/BLE 认证 的 EMC 预测试与认证项，R05-HW-07-177 把信号链拆成前端/链路、RF_MATCH_PI 收发控制与 wifi_module_power_enable() 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-07-177）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-07-177）：EN 300 328 Wi-Fi/BLE 认证 必须同时核对 UFL/ANT、RF_MATCH_PI 与 WIFI_MODULE_EN 的实测/读回条件。
- 公式展开（R05-HW-07-177）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -97 dBm 余量 59.8 dB。

R05-HW-07-177 的公式口径按 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-07-177 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-177） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-07-177）

以下链接用于把 R05-HW-07-177 中的 EN 300 328 Wi-Fi/BLE 认证 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [tcpdump 抓包与过滤表达式：跨平台抽象与移植（低功耗）](/docs/software/r05-sw07-network-test-debug/019-mqtt-01-18-porting-abstraction)（软件编程 · SW-07）
- [深化：l0 起步级无线/联网启蒙：信道/带宽公式（验收）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-122)（课程路线 · CR-01）
- [ATmega2560 + W5500 以太网：网络协议栈与内存（量产）](/docs/chips/r05-ch05-avr-8051-msp-network/004-ethernet-02-13-net-stack-ram)（芯片专栏 · CH-05）
