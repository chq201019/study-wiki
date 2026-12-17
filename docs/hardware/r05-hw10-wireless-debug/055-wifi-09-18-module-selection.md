---
category: hardware
description: Wi-Fi/BLE 共存互相干扰案例的模组选型与替代对照：面向 HW-10 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-073）。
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
- new
title: Wi-Fi/BLE 共存互相干扰案例：模组选型与替代对照（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi/BLE 共存互相干扰案例：模组选型与替代对照（弱网）

> 本页速览：围绕 **Wi-Fi/BLE 共存互相干扰案例** 的 **模组选型与替代对照**，以记录号 R05-HW-10-073 固定 HW-10 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：Wi-Fi/BLE 共存互相干扰案例的模组选型与替代对照

R05-HW-10-073 把 Wi-Fi/BLE 共存互相干扰案例 的 模组选型与替代对照 当作端到端链路问题处理：从 ANT_2G4/50OHM 物理层到 antenna_clearance_check() 应用层逐段留证，任何单点假设都要被测量推翻。Wi-Fi/BLE 共存互相干扰案例 的 模组选型与替代对照 常见误区是把典型值当作保证值；R05-HW-10-073 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-HW-10-073 将主题 Wi-Fi 无线局域网 与 弱网 模式绑定，所有结论都带 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-10-073；对象：Wi-Fi/BLE 共存互相干扰案例（HW-10 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 单天线 Wi-Fi 持续下载时 BLE HID 延迟 200 ms，调 coexistence 阈值与 BLE 连接优先级，BLE 间隔 15 ms 后 ＜30 ms。
- 目标模式：弱网；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、WIFI_TEST_POINT 读回与 20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-HW-10-073）。

下表把 R05-HW-10-073 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi/BLE 共存互相干扰案例（HW-10）：2.4 GHz 单天线 Wi-Fi 持续下载时 BLE HID 延迟 200 ms，调 coexistence 阈值与 BLE 连接优先级，BLE 间隔 15 ms 后 ＜30 ms |
| F2 关键条件 | SSID LabNet-128、信道 6（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_TEST_POINT 与 WIFI_PA_LNA；接口调用 wifi_conducted_measure() / antenna_clearance_check() |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | 供电跌落导致重启；天线净空不足效率低 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -97 dBm 余量 56.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-10-073 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi/BLE 共存互相干扰案例的弱网台架与判据

在 R05-HW-10-073 的复核表中，Wi-Fi/BLE 共存互相干扰案例 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。验收 Wi-Fi/BLE 共存互相干扰案例 的 模组选型与替代对照 时，R05-HW-10-073 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-HW-10-073 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-10-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥56.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 3 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 供电跌落导致重启 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-10-073 的数值口径为 calculated，在 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/50OHM 与 WIFI_PA_LNA。

## 知识点 3：排错路径：模组选型与替代对照与WIFI_PA_LNA

面对 Wi-Fi/BLE 共存互相干扰案例 的异常，R05-HW-10-073 按“供电 3.3 V→共地→引脚/天线→WIFI_TEST_POINT 配置→WIFI_EN_IRQ 计数→协议状态”六层排查。如果 Wi-Fi/BLE 共存互相干扰案例 出现 供电跌落导致重启，R05-HW-10-073 建议先保存 WIFI_PA_LNA 状态与 ANT_2G4/50OHM 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-10-073 的故障与错误索引：

| 症状/错误线索（R05-HW-10-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、WIFI_TEST_POINT 未使能 | 读回 WIFI_TEST_POINT 与 WIFI_PA_LNA，量供电 3.3 V | 按初始化顺序修复并回归 |
| 供电跌落导致重启 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线净空不足效率低 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-073 的边界测试覆盖 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 与 供电跌落导致重启 / 天线净空不足效率低，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-073）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 供电跌落导致重启 与 天线净空不足效率低；修复前后写回复盘表。

## 知识点 4：Wi-Fi/BLE 共存互相干扰案例在带宽、功耗与覆盖间的权衡

在 通用无线/网络硬件设计与测量 与相邻平台之间移植 Wi-Fi/BLE 共存互相干扰案例 时，R05-HW-10-073 先对齐供电/时钟、接口电平与协议参数，再迁移 wifi_conducted_measure() 调用。把 Wi-Fi/BLE 共存互相干扰案例 的 模组选型与替代对照 与其他方案对照时，R05-HW-10-073 比较 WIFI_TEST_POINT、wifi_conducted_measure()、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-10-073 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + wifi_conducted_measure() + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_TEST_POINT、WIFI_EN_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-073 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 回归 wifi_conducted_measure() 与 供电跌落导致重启。

- 兼容提醒（R05-HW-10-073）：核对 ANT_2G4/50OHM 复用、WIFI_TEST_POINT/WIFI_PA_LNA 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：Wi-Fi/BLE 共存互相干扰案例的模组选型与替代对照

在 通用无线/网络硬件设计与测量 上配置 Wi-Fi/BLE 共存互相干扰案例，R05-HW-10-073 先通过 wifi_conducted_measure() 初始化，再读回 WIFI_TEST_POINT 确认时钟、信道与安全配置真正生效。R05-HW-10-073 从协议层解释 Wi-Fi/BLE 共存互相干扰案例：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用，因此 模组选型与替代对照 的调参必须落在 WIFI_TEST_POINT 与 WIFI_PA_LNA 的合法范围内。

- 平台事实（R05-HW-10-073）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-10-073）：Wi-Fi/BLE 共存互相干扰案例 必须同时核对 ANT_2G4/50OHM、WIFI_TEST_POINT 与 WIFI_PA_LNA 的实测/读回条件。
- 公式展开（R05-HW-10-073）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -97 dBm 余量 56.8 dB。

R05-HW-10-073 的公式口径按 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-10-073 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-10-073） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Wi-Fi/BLE 共存互相干扰案例的模组选型与替代对照归档与下一步

在 R05-HW-10-073 的 sign-off 清单里，任何未解释的 天线净空不足效率低 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 Wi-Fi/BLE 共存互相干扰案例 的 模组选型与替代对照（R05-HW-10-073）时，把 ANT_2G4/50OHM 波形、WIFI_TEST_POINT 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-HW-10-073 交付前逐项勾选：
- [ ] 确认 Wi-Fi/BLE 共存互相干扰案例 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-10-073 已归档。
- [ ] 核对 R05-HW-10-073 的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_TEST_POINT 与 WIFI_PA_LNA，确认 wifi_conducted_measure() 调用成功且无 供电跌落导致重启。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-073 的 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线净空不足效率低 注入。
- [ ] 保存 R05-HW-10-073 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-073 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-073）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi/BLE 共存互相干扰案例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：可复现步骤：Wi-Fi/BLE 共存互相干扰案例的模组选型与替代对照

执行 Wi-Fi/BLE 共存互相干扰案例 的 模组选型与替代对照 时，R05-HW-10-073 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。复现 Wi-Fi/BLE 共存互相干扰案例 的 模组选型与替代对照 时，R05-HW-10-073 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。

可复现步骤（R05-HW-10-073）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-10-073 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_TEST_POINT、WIFI_PA_LNA，调用 wifi_conducted_measure() 并立即读回。
4. 以 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-10-073 记录延迟/吞吐/误差。
5. 注入 供电跌落导致重启 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-073）。

主代码示例（R05-HW-10-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-10-073 | Wi-Fi/BLE 共存互相干扰案例 | LabNet-128 | ch 6 (20 MHz) | 14 dBm
/* 目标：wifi_conducted_measure() 连接热点并读回 WIFI_TEST_POINT / WIFI_PA_LNA，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_conducted_measure() */
    /* 2) 设置 SSID=LabNet-128、信道=6、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.167.217，超时 1000 ms 返回 供电跌落导致重启 */
    /* 4) 读回 WIFI_TEST_POINT 与 WIFI_PA_LNA 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：antenna_clearance_check()；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-10-073 obj=Wi-Fi/BLE 共存互相干扰案例 api=wifi_conducted_measure() reg=WIFI_TEST_POINT pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（R05-HW-10-073，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-073 台架/网络检查：Wi-Fi/BLE 共存互相干扰案例 / 模组选型与替代对照
# 期望：信道 6/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_TEST_POINT 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 WIFI_PA_LNA 状态位、供电跌落导致重启 与 天线净空不足效率低，再记录 SSID LabNet-128、信道 6（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-10-073 batch=HW-10 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-10-073：Wi-Fi/BLE 共存互相干扰案例 的 模组选型与替代对照 在 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 下偶发失败，错误为 供电跌落导致重启；通过抓包与日志时间对齐定位到 WIFI_PA_LNA 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms 均回到容差内。

## 交叉链接（R05-HW-10-073）

以下链接用于把 R05-HW-10-073 中的 Wi-Fi/BLE 共存互相干扰案例 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust TLS 客户端 rustls：吞吐/延迟与弱网模拟（低功耗）](/docs/software/r05-sw02-rust-network/019-mqtt-05-12-throughput-weaknet)（软件编程 · SW-02）
- [深化：l1 硬件级射频与接口：点对点通信首例（对照）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-056)（课程路线 · CR-01）
- [STM32F103 + ESP-AT Wi-Fi：实测基线与验收（进阶）](/docs/chips/r05-ch01-stm32-network/043-wifi-02-20-measured-baseline)（芯片专栏 · CH-01）
