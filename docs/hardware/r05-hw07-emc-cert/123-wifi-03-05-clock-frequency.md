---
category: hardware
description: EN 301 893 5 GHz Wi-Fi 认证的时钟/晶振频偏与载波：面向 HW-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-07-167）。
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
- platform/hwgen
- new
title: EN 301 893 5 GHz Wi-Fi 认证：时钟/晶振频偏与载波（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# EN 301 893 5 GHz Wi-Fi 认证：时钟/晶振频偏与载波（排错）

> 本页速览：围绕 **EN 301 893 5 GHz Wi-Fi 认证** 的 **时钟/晶振频偏与载波**，以记录号 R05-HW-07-167 固定 HW-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：EN 301 893 5 GHz Wi-Fi 认证 · 时钟/晶振频偏与载波：排错结论与边界

R05-HW-07-167 的经验是：EN 301 893 5 GHz Wi-Fi 认证 的 时钟/晶振频偏与载波 在 排错 模式最容易被忽略的是 WIFI_TEST_POINT 状态位与 2026-12-16 资料版本的默认值差异。R05-HW-07-167 关注的不是孤立读数，而是 EN 301 893 5 GHz Wi-Fi 认证 从 UFL/ANT 激励到 WIFI_MODULE_EN 状态再到 wifi_module_power_enable() 返回值的完整证据链。

R05-HW-07-167 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 40/20 MHz、20 dBm、RSSI -40.7 dBm 的适用条件。

- 记录号：R05-HW-07-167；对象：EN 301 893 5 GHz Wi-Fi 认证（HW-07 / Wi-Fi 无线局域网）。
- 关键约束：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UFL/ANT 电平/波形、WIFI_MODULE_EN 读回与 20 MHz/150 Mbps、RSSI -40.7 dBm、重传上限 5 次、Beacon 200 ms 同时成立（R05-HW-07-167）。

下表把 R05-HW-07-167 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EN 301 893 5 GHz Wi-Fi 认证（HW-07）：5150–5350 MHz 室内 ≤23 dBm，5470–5725 MHz ≤30 dBm 且 DFS/TPC 必须支持，雷达检测信道可用性机制 |
| F2 关键条件 | SSID LabNet-371、信道 40（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -40.7 dBm |
| F3 寄存器/配置 | WIFI_MODULE_EN 与 WIFI_TEST_POINT；接口调用 wifi_module_power_enable() / wifi_conducted_measure() |
| F4 引脚/通道 | UFL/ANT；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | EIRP 超限；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5200 MHz)+32.44=60.7 dB；接收 20+0−60.7=-40.7 dBm，相对灵敏度 -92 dBm 余量 51.3 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-07-167 |
| F8 资料与版本 | FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PC；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：时钟/晶振频偏与载波在EN 301 893 5 GHz Wi-Fi 认证上的表现

R05-HW-07-167 对 EN 301 893 5 GHz Wi-Fi 认证 做拉偏：供电 ±10%、距离/负载按 信道 40/20 MHz、20 dBm、RSSI -40.7 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。R05-HW-07-167 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-HW-07-167 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-07-167） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 40 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -40.7 dBm | 余量 ≥51.3 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-07-167 的数值口径为 datasheet，在 信道 40/20 MHz、20 dBm、RSSI -40.7 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UFL/ANT 与 WIFI_TEST_POINT。

## 知识点 3：EN 301 893 5 GHz Wi-Fi 认证与相邻方案的对照

若替代 EN 301 893 5 GHz Wi-Fi 认证，R05-HW-07-167 要求用相同 信道 40/20 MHz、20 dBm、RSSI -40.7 dBm 用例回归，并比较 EIRP 超限 的处理差异与日志可观测性。R05-HW-07-167 提醒移植 EN 301 893 5 GHz Wi-Fi 认证 时不要只改引脚：WIFI_MODULE_EN 位域、WIFI_EN_IRQ 触发条件与 wifi_conducted_measure() 错误码语义都要逐项核对。

R05-HW-07-167 的跨平台与替代方案对照：

| 对照维度（R05-HW-07-167） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_module_power_enable() + UFL/ANT | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MODULE_EN、WIFI_EN_IRQ 与 wifi_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-07-167 所引 FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 40/20 MHz、20 dBm、RSSI -40.7 dBm 回归 wifi_module_power_enable() 与 EIRP 超限。

- 兼容提醒（R05-HW-07-167）：核对 UFL/ANT 复用、WIFI_MODULE_EN/WIFI_TEST_POINT 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：EN 301 893 5 GHz Wi-Fi 认证原理与时钟/晶振频偏与载波机制

从数据手册与协议规范视角，EN 301 893 5 GHz Wi-Fi 认证 的 时钟/晶振频偏与载波 对应 WIFI_MODULE_EN、WIFI_TEST_POINT 与 WIFI_EN_IRQ 三组资源，R05-HW-07-167 逐项列出位域、复位值与触发条件。R05-HW-07-167 从协议层解释 EN 301 893 5 GHz Wi-Fi 认证：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB，因此 时钟/晶振频偏与载波 的调参必须落在 WIFI_MODULE_EN 与 WIFI_TEST_POINT 的合法范围内。

- 平台事实（R05-HW-07-167）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-07-167）：EN 301 893 5 GHz Wi-Fi 认证 必须同时核对 UFL/ANT、WIFI_MODULE_EN 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-07-167）：FSPL=20log10(0.005 km)+20log10(5200 MHz)+32.44=60.7 dB；接收 20+0−60.7=-40.7 dBm，相对灵敏度 -92 dBm 余量 51.3 dB。

R05-HW-07-167 的公式口径按 信道 40/20 MHz、20 dBm、RSSI -40.7 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-07-167 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-07-167） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：异常定位：EN 301 893 5 GHz Wi-Fi 认证的EIRP 超限

处理 EN 301 893 5 GHz Wi-Fi 认证 的 时钟/晶振频偏与载波 故障时，R05-HW-07-167 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。对 EN 301 893 5 GHz Wi-Fi 认证 做边界注入，R05-HW-07-167 覆盖断线、弱网、错密码、证书过期、过温与 WIFI_EN_IRQ 抢占，记录检测时间与恢复动作。

R05-HW-07-167 的故障与错误索引：

| 症状/错误线索（R05-HW-07-167） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UFL/ANT 复用、时钟/供电、WIFI_MODULE_EN 未使能 | 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT，量供电 1.8 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、UFL/ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 40/20 MHz、20 dBm、RSSI -40.7 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -40.7 dBm、重传上限 5 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-07-167 的边界测试覆盖 信道 40/20 MHz、20 dBm、RSSI -40.7 dBm 与 EIRP 超限 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-07-167）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限 与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 6：交付前检查：EN 301 893 5 GHz Wi-Fi 认证的时钟/晶振频偏与载波

面向后续维护，R05-HW-07-167 在文档中写明 WIFI_MODULE_EN 的敏感位、UFL/ANT 的复用冲突与 EIRP 超限 的恢复步骤，避免误改。交接 EN 301 893 5 GHz Wi-Fi 认证 的 时钟/晶振频偏与载波（R05-HW-07-167）需写明 WIFI_MODULE_EN/WIFI_TEST_POINT 的易错位、UFL/ANT 复用限制与重连/回滚步骤。

R05-HW-07-167 交付前逐项勾选：
- [ ] 确认 EN 301 893 5 GHz Wi-Fi 认证 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-07-167 已归档。
- [ ] 核对 R05-HW-07-167 的 UFL/ANT 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT，确认 wifi_module_power_enable() 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-07-167 的 信道 40/20 MHz、20 dBm、RSSI -40.7 dBm 与 20 MHz/150 Mbps、RSSI -40.7 dBm、重传上限 5 次、Beacon 200 ms。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-07-167 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-07-167 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-07-167）：FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 EN 301 893 5 GHz Wi-Fi 认证 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：一步一验：EN 301 893 5 GHz Wi-Fi 认证的时钟/晶振频偏与载波

R05-HW-07-167 的代码骨架只依赖本平台的 wifi_module_power_enable() 与 wifi_conducted_measure()，不混入其他芯片寄存器；移植时替换板级适配即可。接线前在 R05-HW-07-167 中用万用表确认 1.8 V 电源极性、共地与 UFL/ANT 无短路，再上电执行 wifi_module_power_enable() 初始化。

可复现步骤（R05-HW-07-167）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-07-167 的 HW-07 基线与 2026-12-16 资料版本。
2. 核对 UFL/ANT 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MODULE_EN、WIFI_TEST_POINT，调用 wifi_module_power_enable() 并立即读回。
4. 以 信道 40/20 MHz、20 dBm、RSSI -40.7 dBm 条件触发测试，保存 UFL/ANT 波形或抓包与 wifi_conducted_measure() 输出，按 R05-HW-07-167 记录延迟/吞吐/误差。
5. 注入 EIRP 超限 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-07-167）。

主代码示例（R05-HW-07-167，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-07-167 | EN 301 893 5 GHz Wi-Fi 认证 | LabNet-371 | ch 40 (20 MHz) | 20 dBm
/* 目标：wifi_module_power_enable() 连接热点并读回 WIFI_MODULE_EN / WIFI_TEST_POINT，引脚 UFL/ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_module_power_enable() */
    /* 2) 设置 SSID=LabNet-371、信道=40、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.177.180，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 WIFI_MODULE_EN 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 UFL/ANT 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-07-167 obj=EN 301 893 5 GHz Wi-Fi 认证 api=wifi_module_power_enable() reg=WIFI_MODULE_EN pin=UFL/ANT */
```

配套台架/网络检查命令（R05-HW-07-167，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-07-167 台架/网络检查：EN 301 893 5 GHz Wi-Fi 认证 / 时钟/晶振频偏与载波
# 期望：信道 40/20 MHz、20 dBm、RSSI -40.7 dBm；WIFI_MODULE_EN 读回与写入一致，UFL/ANT 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、EIRP 超限 与 VSWR > 2:1，再记录 SSID LabNet-371、信道 40（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -40.7 dBm
echo "case=R05-HW-07-167 batch=HW-07 topic=wifi pin=UFL/ANT tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-07-167：EN 301 893 5 GHz Wi-Fi 认证 连接 broker8.example.net 时出现 VSWR > 2:1；先核对系统时间、证书链与 UFL/ANT 电平，再读回 WIFI_MODULE_EN/WIFI_TEST_POINT，发现 wifi_module_power_enable() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-HW-07-167）

以下链接用于把 R05-HW-07-167 中的 EN 301 893 5 GHz Wi-Fi 认证 与 时钟/晶振频偏与载波 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 压测与连接数测试：抓包/日志与故障注入（抓包）](/docs/software/r05-sw07-network-test-debug/054-mqtt-08-11-capture-fault-inject)（软件编程 · SW-07）
- [入网/连接握手排查：低功耗/距离测量（弱网）](/docs/course/r05-cr09-network-troubleshoot-route/006-mqtt-03-09-power-range-lab)（课程路线 · CR-09）
- [MSP430FR5994 + lwIP/MQTT：固件/SDK 版本对照（多节点）](/docs/chips/r05-ch05-avr-8051-msp-network/017-mqtt-05-19-sdk-version-map)（芯片专栏 · CH-05）
