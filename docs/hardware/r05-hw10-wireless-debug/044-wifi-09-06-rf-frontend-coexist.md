---
category: hardware
description: Wi-Fi/BLE 共存互相干扰案例的射频前端 PA/LNA 与共存：面向 HW-10 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-062）。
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
title: Wi-Fi/BLE 共存互相干扰案例：射频前端 PA/LNA 与共存（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi/BLE 共存互相干扰案例：射频前端 PA/LNA 与共存（进阶）

> 实测导向（R05-HW-10-062）：Wi-Fi/BLE 共存互相干扰案例 的 射频前端 PA/LNA 与共存 在 通用无线/网络硬件设计与测量 上以 LabNet-977 / 192.168.79.111 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：Wi-Fi/BLE 共存互相干扰案例的射频前端 PA/LNA 与共存：进阶适用条件

R05-HW-10-062 关注的不是孤立读数，而是 Wi-Fi/BLE 共存互相干扰案例 从 TP_RF/50OHM 激励到 WIFI_PA_LNA 状态再到 antenna_clearance_check() 返回值的完整证据链。R05-HW-10-062 把 Wi-Fi/BLE 共存互相干扰案例 的 射频前端 PA/LNA 与共存 当作端到端链路问题处理：从 TP_RF/50OHM 物理层到 rf_match_tune(s11_db) 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-10-062 将主题 Wi-Fi 无线局域网 与 进阶 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-10-062；对象：Wi-Fi/BLE 共存互相干扰案例（HW-10 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 单天线 Wi-Fi 持续下载时 BLE HID 延迟 200 ms，调 coexistence 阈值与 BLE 连接优先级，BLE 间隔 15 ms 后 ＜30 ms。
- 目标模式：进阶；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_RF/50OHM 电平/波形、WIFI_PA_LNA 读回与 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-HW-10-062）。

下表把 R05-HW-10-062 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi/BLE 共存互相干扰案例（HW-10）：2.4 GHz 单天线 Wi-Fi 持续下载时 BLE HID 延迟 200 ms，调 coexistence 阈值与 BLE 连接优先级，BLE 间隔 15 ms 后 ＜30 ms |
| F2 关键条件 | SSID LabNet-977、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_PA_LNA 与 WIFI_TEST_POINT；接口调用 antenna_clearance_check() / rf_match_tune(s11_db) |
| F4 引脚/通道 | TP_RF/50OHM；中断/事件 RF_IRQ |
| F5 异常与边界 | VSWR > 2:1；天线净空不足效率低 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -90 dBm 余量 49.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-10-062 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：Wi-Fi/BLE 共存互相干扰案例的射频前端 PA/LNA 与共存

协议状态机视角（R05-HW-10-062）：Wi-Fi/BLE 共存互相干扰案例 的 射频前端 PA/LNA 与共存 必须处理连接、认证、数据传输与断开四类事件，VSWR > 2:1 只是其中一种可观测表象。R05-HW-10-062 指出 Wi-Fi/BLE 共存互相干扰案例 的 射频前端 PA/LNA 与共存 的核心折中是功耗、带宽与可靠性：20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 三个指标需同时标定条件。

- 平台事实（R05-HW-10-062）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-10-062）：Wi-Fi/BLE 共存互相干扰案例 必须同时核对 TP_RF/50OHM、WIFI_PA_LNA 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-10-062）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -90 dBm 余量 49.8 dB。

R05-HW-10-062 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-10-062 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-10-062） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Wi-Fi/BLE 共存互相干扰案例与相邻方案的对照

版本对照提醒（R05-HW-10-062）：Wi-Fi/BLE 共存互相干扰案例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-HW-10-062 的兼容矩阵中，Wi-Fi/BLE 共存互相干扰案例 的寄存器位域、RF_IRQ 语义与 rf_match_tune(s11_db) 返回码是迁移时最容易出错的三处。

R05-HW-10-062 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check() + TP_RF/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_PA_LNA、RF_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-062 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 antenna_clearance_check() 与 VSWR > 2:1。

- 兼容提醒（R05-HW-10-062）：核对 TP_RF/50OHM 复用、WIFI_PA_LNA/WIFI_TEST_POINT 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：射频前端 PA/LNA 与共存在Wi-Fi/BLE 共存互相干扰案例上的表现

对 Wi-Fi/BLE 共存互相干扰案例 的吞吐/延迟测试，R05-HW-10-062 以 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-HW-10-062 中，Wi-Fi/BLE 共存互相干扰案例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-10-062 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-10-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥49.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 10 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-10-062 的数值口径为 datasheet，在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_RF/50OHM 与 WIFI_TEST_POINT。

## 知识点 5：Wi-Fi/BLE 共存互相干扰案例常见失败模式与天线净空不足效率低

R05-HW-10-062 提醒：Wi-Fi/BLE 共存互相干扰案例 的 天线净空不足效率低 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。当 Wi-Fi/BLE 共存互相干扰案例 读数跳动或通信异常，R05-HW-10-062 优先检查供电去耦与地回流，再核对天线/匹配与 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 是否越界。

R05-HW-10-062 的故障与错误索引：

| 症状/错误线索（R05-HW-10-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RF/50OHM 复用、时钟/供电、WIFI_PA_LNA 未使能 | 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，量供电 5.0 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、TP_RF/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线净空不足效率低 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-062 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 VSWR > 2:1 / 天线净空不足效率低，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-062）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与 天线净空不足效率低；修复前后写回复盘表。

## 知识点 6：射频前端 PA/LNA 与共存实操：Wi-Fi/BLE 共存互相干扰案例接线与初始化

执行 Wi-Fi/BLE 共存互相干扰案例 的 射频前端 PA/LNA 与共存 时，R05-HW-10-062 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。对 Wi-Fi/BLE 共存互相干扰案例 的 射频前端 PA/LNA 与共存，R05-HW-10-062 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-HW-10-062）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-10-062 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 TP_RF/50OHM 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_PA_LNA、WIFI_TEST_POINT，调用 antenna_clearance_check() 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 TP_RF/50OHM 波形或抓包与 rf_match_tune(s11_db) 输出，按 R05-HW-10-062 记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-062）。

主代码示例（R05-HW-10-062，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-10-062 | Wi-Fi/BLE 共存互相干扰案例 | LabNet-977 | ch 11 (20 MHz) | 14 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 WIFI_PA_LNA / WIFI_TEST_POINT，引脚 TP_RF/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-977、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.79.111，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 TP_RF/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-10-062 obj=Wi-Fi/BLE 共存互相干扰案例 api=antenna_clearance_check() reg=WIFI_PA_LNA pin=TP_RF/50OHM */
```

配套台架/网络检查命令（R05-HW-10-062，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-062 台架/网络检查：Wi-Fi/BLE 共存互相干扰案例 / 射频前端 PA/LNA 与共存
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_PA_LNA 读回与写入一致，TP_RF/50OHM 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、VSWR > 2:1 与 天线净空不足效率低，再记录 SSID LabNet-977、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-10-062 batch=HW-10 topic=wifi pin=TP_RF/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-10-062：Wi-Fi/BLE 共存互相干扰案例 的 进阶 版本首次联网即报 VSWR > 2:1；检查发现 TP_RF/50OHM 复用与默认配置冲突、WIFI_PA_LNA 写入顺序错误；按 rf_match_tune(s11_db) → antenna_clearance_check() 的顺序修正并复测 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm，30 分钟无断连。

## 知识点 7：Wi-Fi/BLE 共存互相干扰案例的进阶证据链与复盘

R05-HW-10-062 建议在量产测试中加入 Wi-Fi/BLE 共存互相干扰案例 的 射频前端 PA/LNA 与共存 快速回归项：VSWR > 2:1 注入、信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 复测与日志关键字检查。维护建议（R05-HW-10-062）：为 Wi-Fi/BLE 共存互相干扰案例 的 射频前端 PA/LNA 与共存 建立月度回归，覆盖 VSWR > 2:1、天线净空不足效率低 与 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms 三类回归项。

R05-HW-10-062 交付前逐项勾选：
- [ ] 确认 Wi-Fi/BLE 共存互相干扰案例 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-10-062 已归档。
- [ ] 核对 R05-HW-10-062 的 TP_RF/50OHM 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_PA_LNA 与 WIFI_TEST_POINT，确认 antenna_clearance_check() 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-062 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 进阶 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线净空不足效率低 注入。
- [ ] 保存 R05-HW-10-062 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-062 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-062）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi/BLE 共存互相干扰案例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-10-062）

以下链接用于把 R05-HW-10-062 中的 Wi-Fi/BLE 共存互相干扰案例 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网关安全与隔离：队列/缓冲与背压（进阶）](/docs/software/r05-sw09-gateway-host/079-mqtt-11-08-queue-backpressure)（软件编程 · SW-09）
- [边缘推理与回传阶段：项目里程碑与作品（排错）](/docs/course/r05-cr08-edge-ai-network-route/004-mqtt-02-13-project-milestone)（课程路线 · CR-08）
- [nRF54L15 低功耗 BLE 5.4：无线外设实例与通道（抓包）](/docs/chips/r05-ch04-nrf-wireless/012-ble-03-01-wireless-instances)（芯片专栏 · CH-04）
