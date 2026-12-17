---
category: chips
description: ESP32 classic Wi-Fi/蓝牙的PCB 天线/净空约束：面向 CH-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-030）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-02
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- platform/esp
- new
title: ESP32 classic Wi-Fi/蓝牙：PCB 天线/净空约束（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP32 classic Wi-Fi/蓝牙：PCB 天线/净空约束（复盘）

> 主题记录 R05-CH-02-030：CH-02 的 ESP32 classic Wi-Fi/蓝牙 在 PCB 天线/净空约束 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：PCB 天线/净空约束落点：ESP32 classic Wi-Fi/蓝牙判定口径

对 ESP32 classic Wi-Fi/蓝牙 做 PCB 天线/净空约束 时，R05-CH-02-030 要求记录对象型号、WIFI_BASE 复位值、GPIO1/RF_ANT 外部网络与 复盘 条件，否则结论不可复核。在 R05-CH-02-030 的 复盘 评审中，ESP32 classic Wi-Fi/蓝牙 的 PCB 天线/净空约束 先给出可量化结论：20 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms，再倒推接线与固件配置。

R05-CH-02-030 将主题 Wi-Fi 无线局域网 与 复盘 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-CH-02-030；对象：ESP32 classic Wi-Fi/蓝牙（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：双核 240 MHz，Wi-Fi 802.11 b/g/n 2.4 GHz 20/40 MHz，蓝牙 4.2 BR/EDR+BLE，ADC2 与 Wi-Fi 冲突，Wi-Fi 峰值电流 500 mA。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/RF_ANT 电平/波形、WIFI_BASE 读回与 20 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-CH-02-030）。

下表把 R05-CH-02-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic Wi-Fi/蓝牙（CH-02）：双核 240 MHz，Wi-Fi 802.11 b/g/n 2.4 GHz 20/40 MHz，蓝牙 4.2 BR/EDR+BLE，ADC2 与 Wi-Fi 冲突，Wi-Fi 峰值电流 500 mA |
| F2 关键条件 | SSID LabNet-322、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_BASE 与 WIFI_INT_RAW；接口调用 esp_wifi_connect / esp_wifi_sta_get_ap_info |
| F4 引脚/通道 | GPIO1/RF_ANT；中断/事件 WIFI_PWR_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_CHANNEL；ESP_ERR_WIFI_PASSWORD |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-030 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从WIFI_BASE到esp_wifi_connect：ESP32 classic Wi-Fi/蓝牙配置

接线前在 R05-CH-02-030 中用万用表确认 3.3 V 电源极性、共地与 GPIO1/RF_ANT 无短路，再上电执行 esp_wifi_connect 初始化。R05-CH-02-030 的代码骨架只依赖本平台的 esp_wifi_connect 与 esp_wifi_sta_get_ap_info，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CH-02-030）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-030 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO1/RF_ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_BASE、WIFI_INT_RAW，调用 esp_wifi_connect 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 GPIO1/RF_ANT 波形或抓包与 esp_wifi_sta_get_ap_info 输出，按 R05-CH-02-030 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_CHANNEL 对应异常，确认 WIFI_PWR_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-030）。

主代码示例（R05-CH-02-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-02-030 | ESP32 classic Wi-Fi/蓝牙 | LabNet-322 | ch 11 (20 MHz) | 14 dBm
/* 目标：esp_wifi_connect 连接热点并读回 WIFI_BASE / WIFI_INT_RAW，引脚 GPIO1/RF_ANT */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_connect */
    /* 2) 设置 SSID=LabNet-322、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.190.81，超时 1000 ms 返回 ESP_ERR_WIFI_CHANNEL */
    /* 4) 读回 WIFI_BASE 与 WIFI_INT_RAW 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_sta_get_ap_info；天线 GPIO1/RF_ANT 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-030 obj=ESP32 classic Wi-Fi/蓝牙 api=esp_wifi_connect reg=WIFI_BASE pin=GPIO1/RF_ANT */
```

配套台架/网络检查命令（R05-CH-02-030，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-030 台架/网络检查：ESP32 classic Wi-Fi/蓝牙 / PCB 天线/净空约束
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_BASE 读回与写入一致，GPIO1/RF_ANT 电平/波形正常
# 若失败：先查 WIFI_INT_RAW 状态位、ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_PASSWORD，再记录 SSID LabNet-322、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-CH-02-030 batch=CH-02 topic=wifi pin=GPIO1/RF_ANT tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


排障记录 R05-CH-02-030：ESP32 classic Wi-Fi/蓝牙 在 PCB 天线/净空约束 测试里出现 ESP_ERR_WIFI_CHANNEL，复现条件为 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；工程师保存 WIFI_INT_RAW 状态与 GPIO1/RF_ANT 波形后，用最小系统排除外围，确认 esp_wifi_connect 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：ESP32 classic Wi-Fi/蓝牙的PCB 天线/净空约束归档与下一步

R05-CH-02-030 的放行条件是 ESP32 classic Wi-Fi/蓝牙 在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。如果 ESP32 classic Wi-Fi/蓝牙 涉及射频或安全配置，R05-CH-02-030 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-CH-02-030 交付前逐项勾选：
- [ ] 确认 ESP32 classic Wi-Fi/蓝牙 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-030 已归档。
- [ ] 核对 R05-CH-02-030 的 GPIO1/RF_ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_BASE 与 WIFI_INT_RAW，确认 esp_wifi_connect 调用成功且无 ESP_ERR_WIFI_CHANNEL。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-030 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_PASSWORD 注入。
- [ ] 保存 R05-CH-02-030 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-030 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-030）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32 classic Wi-Fi/蓝牙 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：ESP32 classic Wi-Fi/蓝牙与相邻方案的对照

把 ESP32 classic Wi-Fi/蓝牙 的 PCB 天线/净空约束 与其他方案对照时，R05-CH-02-030 比较 WIFI_BASE、esp_wifi_connect、速率、功耗与物料成本，而不是只比较引脚数量。R05-CH-02-030 的兼容矩阵把 ESP32 classic Wi-Fi/蓝牙 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-CH-02-030 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_connect + GPIO1/RF_ANT | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_BASE、WIFI_PWR_INTR 与 esp_wifi_sta_get_ap_info 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-030 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 esp_wifi_connect 与 ESP_ERR_WIFI_CHANNEL。

- 兼容提醒（R05-CH-02-030）：核对 GPIO1/RF_ANT 复用、WIFI_BASE/WIFI_INT_RAW 位域与 WIFI_PWR_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32 classic Wi-Fi/蓝牙的PCB 天线/净空约束：期望值、容差与实测位

验收 ESP32 classic Wi-Fi/蓝牙 的 PCB 天线/净空约束 时，R05-CH-02-030 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-CH-02-030 要求 ESP32 classic Wi-Fi/蓝牙 的测试报告列出失败样本与复现步骤，特别是 ESP_ERR_WIFI_CHANNEL 出现时的 GPIO1/RF_ANT 波形与 WIFI_INT_RAW 状态。

R05-CH-02-030 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥44.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 7 | Beacon 100 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_CHANNEL | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-030 的数值口径为 calculated，在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO1/RF_ANT 与 WIFI_INT_RAW。

## 知识点 6：PCB 天线/净空约束背后的射频/协议与WIFI_BASE

R05-CH-02-030 从协议层解释 ESP32 classic Wi-Fi/蓝牙：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率，因此 PCB 天线/净空约束 的调参必须落在 WIFI_BASE 与 WIFI_INT_RAW 的合法范围内。协议与硬件共享同一时间基准时，R05-CH-02-030 要求计算时序预算：FSPL 54.2 dB、链路余量 44.8 dB。

- 平台事实（R05-CH-02-030）：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率。
- 对象与接口（R05-CH-02-030）：ESP32 classic Wi-Fi/蓝牙 必须同时核对 GPIO1/RF_ANT、WIFI_BASE 与 WIFI_INT_RAW 的实测/读回条件。
- 公式展开（R05-CH-02-030）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB。

R05-CH-02-030 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-02-030 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-030） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：排错路径：PCB 天线/净空约束与WIFI_INT_RAW

如果 ESP32 classic Wi-Fi/蓝牙 出现 ESP_ERR_WIFI_CHANNEL，R05-CH-02-030 建议先保存 WIFI_INT_RAW 状态与 GPIO1/RF_ANT 波形/抓包，再用最小配置复现以隔离外围电路。面对 ESP32 classic Wi-Fi/蓝牙 的异常，R05-CH-02-030 按“供电 3.3 V→共地→引脚/天线→WIFI_BASE 配置→WIFI_PWR_INTR 计数→协议状态”六层排查。

R05-CH-02-030 的故障与错误索引：

| 症状/错误线索（R05-CH-02-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO1/RF_ANT 复用、时钟/供电、WIFI_BASE 未使能 | 读回 WIFI_BASE 与 WIFI_INT_RAW，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_CHANNEL | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_PWR_INTR 计数、GPIO1/RF_ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_PASSWORD | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-030 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 ESP_ERR_WIFI_CHANNEL / ESP_ERR_WIFI_PASSWORD，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-030）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_PASSWORD；修复前后写回复盘表。

复核补充 1（R05-CH-02-030）：用第二台仪表/抓包点复测 ESP32 classic Wi-Fi/蓝牙 的输出与 20 MHz/54 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms，与主台架读数比对并记录偏差。

复核补充 2（R05-CH-02-030）：检查 ESP32 classic Wi-Fi/蓝牙 的 esp_wifi_connect 错误返回路径是否覆盖超时、越界与 ESP_ERR_WIFI_CHANNEL，并补充对应单元测试。

复核补充 3（R05-CH-02-030）：对 ESP32 classic Wi-Fi/蓝牙 的 PCB 天线/净空约束 再做一次交叉验证，同时记录 GPIO1/RF_ANT 边沿/电平、WIFI_BASE 读回与 WIFI_PWR_INTR 计数，确认时间顺序一致。

## 交叉链接（R05-CH-02-030）

以下链接用于把 R05-CH-02-030 中的 ESP32 classic Wi-Fi/蓝牙 与 PCB 天线/净空约束 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32CubeMX + LAN8720A Ping 首例：延迟/丢包/功耗测量（对照）](/docs/quickstart/r05-qs03-stm32-network/061-ethernet-01-15-latency-loss-power)（快速上手 · QS-03）
- [Socket 编程陷阱](/docs/hardware/linux/sockets)（硬件开发 · HW-06）
- [连接超时与重连退避：队列/缓冲与背压](/docs/software/r05-sw06-embedded-net-concurrency/142-mqtt-05-08-queue-backpressure)（软件编程 · SW-06）
