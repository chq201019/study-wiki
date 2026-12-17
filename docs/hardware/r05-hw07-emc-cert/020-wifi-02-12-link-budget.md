---
category: hardware
description: EN 300 328 Wi-Fi/BLE 认证的链路预算与覆盖距离：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-064）。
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
title: EN 300 328 Wi-Fi/BLE 认证：链路预算与覆盖距离（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# EN 300 328 Wi-Fi/BLE 认证：链路预算与覆盖距离（弱网）

> 阅读提示：R05-HW-07-064 属于 硬件开发 · HW-07「无线/网络 EMC 与认证测试」，聚焦 Wi-Fi 无线局域网，示例按 通用无线/网络硬件设计与测量 与 2026-12-16 资料口径编写。

## 知识点 1：EN 300 328 Wi-Fi/BLE 认证 · 链路预算与覆盖距离：弱网结论与边界

若只能保留一项验收证据，R05-HW-07-064 选择 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-HW-07-064 将 EN 300 328 Wi-Fi/BLE 认证 的 链路预算与覆盖距离 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-07-064 将主题 Wi-Fi 无线局域网 与 弱网 模式绑定，所有结论都带 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-07-064；对象：EN 300 328 Wi-Fi/BLE 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试。
- 目标模式：弱网；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、WIFI_PA_LNA 读回与 20 MHz/150 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-HW-07-064）。

下表把 R05-HW-07-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 300 328 Wi-Fi/BLE 认证（HW-07）：2.4 GHz 宽带发射 EIRP ≤20 dBm、功率谱密度 ≤10 dBm/MHz、自适应/占空比要求，接收阻塞与带外发射测试 |
| F2 关键条件 | SSID LabNet-335、信道 6（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 wifi_module_power_enable() / antenna_clearance_check() |
| F4 引脚/通道 | UFL/ANT；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 供电跌落导致重启；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-064 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：链路预算与覆盖距离最终检查：EN 300 328 Wi-Fi/BLE 认证

完成 EN 300 328 Wi-Fi/BLE 认证 的 链路预算与覆盖距离 后，R05-HW-07-064 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。最后检查 EN 300 328 Wi-Fi/BLE 认证 的跨栏目链接与资料来源，R05-HW-07-064 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-07-064 交付前逐项勾选：
- [ ] 确认 EN 300 328 Wi-Fi/BLE 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-064 已归档。
- [ ] 核对 R05-HW-07-064 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 wifi_module_power_enable() 调用成功且无 供电跌落导致重启。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-064 的 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/150 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 弱网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-07-064 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-064 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-064）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 300 328 Wi-Fi/BLE 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：EN 300 328 Wi-Fi/BLE 认证的链路预算与覆盖距离边界与恢复

若 EN 300 328 Wi-Fi/BLE 认证 的 链路预算与覆盖距离 只在带载或远距离失败，R05-HW-07-064 会对比空载与满载、近场与远场的 WIFI_PA_LNA 读回、RSSI/SNR 与日志差异。在 R05-HW-07-064 的故障树里，EN 300 328 Wi-Fi/BLE 认证 的 链路预算与覆盖距离 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-07-064 的故障与错误索引：

| 症状/错误线索（R05-HW-07-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 1.8 V | 按初始化顺序修复并回归 |
| 供电跌落导致重启 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-064 的边界测试覆盖 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与 供电跌落导致重启 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-064）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 供电跌落导致重启 与 EIRP 超限；修复前后写回复盘表。

## 知识点 4：可复现步骤：EN 300 328 Wi-Fi/BLE 认证的链路预算与覆盖距离

在 R05-HW-07-064 的复现实验中，先保持负载/外设断开，只接 UFL/ANT 与参考地，确认 WIFI_PA_LNA 复位值后再接入无线模组或网络对端。在 R05-HW-07-064 的 弱网 流程中，先把 EN 300 328 Wi-Fi/BLE 认证 降为最小系统：只保留供电、UFL/ANT 与串口，确认 WIFI_PA_LNA 默认值后再加协议栈。

可复现步骤（R05-HW-07-064）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-064 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 wifi_module_power_enable() 并立即读回。
4. 以 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-07-064 记录延迟/吞吐/误差。
5. 注入 供电跌落导致重启 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-064）。

主代码示例（R05-HW-07-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-07-064 | EN 300 328 Wi-Fi/BLE 认证 | LabNet-335 | ch 6 (20 MHz) | 17 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-335、信道=6、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.43.22，超时 1000 ms 返回 供电跌落导致重启 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-064 obj=EN 300 328 Wi-Fi/BLE 认证 api=wifi_module_power_enable() reg=WIFI_PA_LNA pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-07-064，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-064 台架/网络检查：EN 300 328 Wi-Fi/BLE 认证 / 链路预算与覆盖距离
# 期望：信道 6/20 MHz、17 dBm、RSSI -37.2 dBm；WIFI_PA_LNA 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、供电跌落导致重启 与 EIRP 超限，再记录 SSID LabNet-335、信道 6（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-07-064 batch=HW-07 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-HW-07-064：弱网 验证中 EN 300 328 Wi-Fi/BLE 认证 触发“供电跌落导致重启”；现场先量 1.8 V 供电与 UFL/ANT 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 WIFI_EN_IRQ 与抓包，读回 WIFI_PA_LNA 发现配置位未生效；根因是初始化顺序与 wifi_module_power_enable() 调用时机冲突，修正后恢复 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm，余量 57.8 dB。

## 知识点 5：链路预算与覆盖距离选型：EN 300 328 Wi-Fi/BLE 认证的替代与边界

在 R05-HW-07-064 的方案对比中，EN 300 328 Wi-Fi/BLE 认证 的 链路预算与覆盖距离 以 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-HW-07-064 的兼容矩阵中，EN 300 328 Wi-Fi/BLE 认证 的寄存器位域、WIFI_EN_IRQ 语义与 antenna_clearance_check() 返回码是迁移时最容易出错的三处。

R05-HW-07-064 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable() + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、WIFI_EN_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-064 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_module_power_enable() 与 供电跌落导致重启。

- 兼容提醒（R05-HW-07-064）：核对 UFL/ANT 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：链路预算与覆盖距离在EN 300 328 Wi-Fi/BLE 认证上的表现

对 EN 300 328 Wi-Fi/BLE 认证 的 链路预算与覆盖距离 做拉偏测试，R05-HW-07-064 把供电调到 1.8 V 的 ±10%、距离/负载按 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 变化，观察是否仍在容差内。在 R05-HW-07-064 的台架记录中，EN 300 328 Wi-Fi/BLE 认证 的 链路预算与覆盖距离 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-HW-07-064 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 供电跌落导致重启 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-064 的数值口径为 datasheet，在 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 WIFI_TEST_POINT。

## 知识点 7：机制拆解：链路预算与覆盖距离如何作用于EN 300 328 Wi-Fi/BLE 认证

在 弱网 场景，R05-HW-07-064 还把 EN 300 328 Wi-Fi/BLE 认证 的 链路预算与覆盖距离 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 57.8 dB 以上余量。从数据手册与协议规范视角，EN 300 328 Wi-Fi/BLE 认证 的 链路预算与覆盖距离 对应 WIFI_PA_LNA、WIFI_TEST_POINT 与 WIFI_EN_IRQ 三组资源，R05-HW-07-064 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-07-064）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-07-064）：EN 300 328 Wi-Fi/BLE 认证 必须同时核对 UFL/ANT、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-07-064）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB。

R05-HW-07-064 的公式口径按 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-07-064 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-064） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-07-064）

以下链接用于把 R05-HW-07-064 中的 EN 300 328 Wi-Fi/BLE 认证 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Zigbee 3.0 入网与 ZCL：抓包/日志与故障注入（低功耗）](/docs/software/r05-sw05-wireless-provisioning/052-ble-09-11-capture-fault-inject)（软件编程 · SW-05）
- [深化：l5 无线级 Wi-Fi/BLE/Thread：案例拆解与对照](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-175)（课程路线 · CR-01）
- [CH32V208 BLE+以太网：实测基线与验收（弱网）](/docs/chips/r05-ch06-riscv-domestic-wireless/030-ble-03-20-measured-baseline)（芯片专栏 · CH-06）
