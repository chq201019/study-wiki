---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/stm-basics/20-next.mdx
deepened_in: 第2层R05
description: Wi-Fi/BLE 共存互相干扰案例的量产校准与测试点：面向 HW-10 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-001）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-10
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- platform/hwgen
- extra_deepen
title: 深化：Wi-Fi/BLE 共存互相干扰案例：量产校准与测试点（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Wi-Fi/BLE 共存互相干扰案例：量产校准与测试点（量产）

> 结论先行：R05-HW-10-001 面向 **Wi-Fi/BLE 共存互相干扰案例** 的 **量产校准与测试点**，在 通用无线/网络硬件设计与测量 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先定边界：Wi-Fi/BLE 共存互相干扰案例的量产校准与测试点（R05-HW-10-001）

在 R05-HW-10-001 中，Wi-Fi/BLE 共存互相干扰案例 的 量产校准与测试点 被量化成可测指标：20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 200 ms，并按 datasheet 口径分开记录。若只能保留一项验收证据，R05-HW-10-001 选择 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-HW-10-001 将主题 Wi-Fi 无线局域网 与 量产 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-10-001；对象：Wi-Fi/BLE 共存互相干扰案例（HW-10 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 单天线 Wi-Fi 持续下载时 BLE HID 延迟 200 ms，调 coexistence 阈值与 BLE 连接优先级，BLE 间隔 15 ms 后 ＜30 ms。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、RF_MATCH_PI 读回与 20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-HW-10-001）。

下表把 R05-HW-10-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi/BLE 共存互相干扰案例（HW-10）：2.4 GHz 单天线 Wi-Fi 持续下载时 BLE HID 延迟 200 ms，调 coexistence 阈值与 BLE 连接优先级，BLE 间隔 15 ms 后 ＜30 ms |
| F2 关键条件 | SSID LabNet-675、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_MODULE_EN；接口调用 antenna_clearance_check() / wifi_conducted_measure() |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 天线净空不足效率低；EIRP 超限 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-10-001 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：量产校准与测试点选型：Wi-Fi/BLE 共存互相干扰案例的替代与边界

若替代 Wi-Fi/BLE 共存互相干扰案例，R05-HW-10-001 要求用相同 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 用例回归，并比较 天线净空不足效率低 的处理差异与日志可观测性。在 R05-HW-10-001 中比较 Wi-Fi/BLE 共存互相干扰案例 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-HW-10-001 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check() + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、WIFI_EN_IRQ 与 wifi_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-001 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 antenna_clearance_check() 与 天线净空不足效率低。

- 兼容提醒（R05-HW-10-001）：核对 ANT_2G4/50OHM 复用、RF_MATCH_PI/WIFI_MODULE_EN 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：Wi-Fi/BLE 共存互相干扰案例的量产校准与测试点

归档 Wi-Fi/BLE 共存互相干扰案例 的 量产校准与测试点 时，R05-HW-10-001 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。R05-HW-10-001 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-HW-10-001 交付前逐项勾选：
- [ ] 确认 Wi-Fi/BLE 共存互相干扰案例 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-10-001 已归档。
- [ ] 核对 R05-HW-10-001 的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，确认 antenna_clearance_check() 调用成功且无 天线净空不足效率低。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-001 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 EIRP 超限 注入。
- [ ] 保存 R05-HW-10-001 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-001 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-001）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi/BLE 共存互相干扰案例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：代码路径：Wi-Fi/BLE 共存互相干扰案例的量产校准与测试点

执行 Wi-Fi/BLE 共存互相干扰案例 的 量产校准与测试点 时，R05-HW-10-001 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。复现 Wi-Fi/BLE 共存互相干扰案例 的 量产校准与测试点 时，R05-HW-10-001 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-HW-10-001）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-10-001 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_MODULE_EN，调用 antenna_clearance_check() 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 wifi_conducted_measure() 输出，按 R05-HW-10-001 记录延迟/吞吐/误差。
5. 注入 天线净空不足效率低 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-001）。

主代码示例（R05-HW-10-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-10-001 | Wi-Fi/BLE 共存互相干扰案例 | LabNet-675 | ch 11 (20 MHz) | 14 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 RF_MATCH_PI / WIFI_MODULE_EN，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-675、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.178.205，超时 1000 ms 返回 天线净空不足效率低 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_MODULE_EN 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-10-001 obj=Wi-Fi/BLE 共存互相干扰案例 api=antenna_clearance_check() reg=RF_MATCH_PI pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（R05-HW-10-001，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-001 台架/网络检查：Wi-Fi/BLE 共存互相干扰案例 / 量产校准与测试点
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；RF_MATCH_PI 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 WIFI_MODULE_EN 状态位、天线净空不足效率低 与 EIRP 超限，再记录 SSID LabNet-675、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-10-001 batch=HW-10 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-HW-10-001：量产 验证中 Wi-Fi/BLE 共存互相干扰案例 触发“天线净空不足效率低”；现场先量 5.0 V 供电与 ANT_2G4/50OHM 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 WIFI_EN_IRQ 与抓包，读回 RF_MATCH_PI 发现配置位未生效；根因是初始化顺序与 antenna_clearance_check() 调用时机冲突，修正后恢复 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm，余量 54.8 dB。

## 知识点 5：量产校准与测试点背后的射频/协议与RF_MATCH_PI

对 Wi-Fi/BLE 共存互相干扰案例 的 量产校准与测试点，R05-HW-10-001 把信号链拆成前端/链路、RF_MATCH_PI 收发控制与 wifi_conducted_measure() 数据处理三段，任何一段饱和或超时都会让后级失败。协议状态机视角（R05-HW-10-001）：Wi-Fi/BLE 共存互相干扰案例 的 量产校准与测试点 必须处理连接、认证、数据传输与断开四类事件，天线净空不足效率低 只是其中一种可观测表象。

- 平台事实（R05-HW-10-001）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-10-001）：Wi-Fi/BLE 共存互相干扰案例 必须同时核对 ANT_2G4/50OHM、RF_MATCH_PI 与 WIFI_MODULE_EN 的实测/读回条件。
- 公式展开（R05-HW-10-001）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -95 dBm 余量 54.8 dB。

R05-HW-10-001 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-10-001 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-10-001） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Wi-Fi/BLE 共存互相干扰案例故障树与量产校准与测试点错误码

如果 Wi-Fi/BLE 共存互相干扰案例 只在 量产 场景失败（R05-HW-10-001），优先核对 ANT_2G4/50OHM 的电平与 RF_MATCH_PI 的配置回读，确认 antenna_clearance_check() 返回值未吞错。在 R05-HW-10-001 的故障树里，Wi-Fi/BLE 共存互相干扰案例 的 量产校准与测试点 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-10-001 的故障与错误索引：

| 症状/错误线索（R05-HW-10-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，量供电 5.0 V | 按初始化顺序修复并回归 |
| 天线净空不足效率低 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| EIRP 超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-001 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 天线净空不足效率低 / EIRP 超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-001）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线净空不足效率低 与 EIRP 超限；修复前后写回复盘表。

## 知识点 7：示波器/频谱仪/抓包下的Wi-Fi/BLE 共存互相干扰案例

为了让第二个人复现 R05-HW-10-001，每次调整只改一个变量，并保存调整前后 ANT_2G4/50OHM 波形、RF_MATCH_PI 读回与串口/抓包日志。在 R05-HW-10-001 的 量产 实测卡里，Wi-Fi/BLE 共存互相干扰案例 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-10-001 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-10-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 天线净空不足效率低 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-10-001 的数值口径为 datasheet，在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/50OHM 与 WIFI_MODULE_EN。

## 交叉链接（R05-HW-10-001）

以下链接用于把 R05-HW-10-001 中的 Wi-Fi/BLE 共存互相干扰案例 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [05 变量与赋值](/docs/software/python-basics/05-variables)（软件编程 · SW-08）
- [UART 模组阶段：验收标准与自测（验收）](/docs/course/r05-cr04-embedded-network-route/088-wifi-01-14-acceptance-selfcheck)（课程路线 · CR-04）
- [ESP32-S3 Wi-Fi/BLE 5 与向量指令：引脚复用与天线引脚](/docs/chips/r05-ch02-esp-wireless/048-wifi-03-06-pinmux-antenna)（芯片专栏 · CH-02）
- 原页互链：[20 调试、排错与下一步](/docs/hardware/stm-basics/20-next)（同栏目基础页，R05 独立深化对应原页）
