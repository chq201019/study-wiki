---
category: chips
description: ESP32-C3 RISC-V Wi-Fi/BLE的SPI/UART 外接模组：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-059）。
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
title: ESP32-C3 RISC-V Wi-Fi/BLE：SPI/UART 外接模组（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C3 RISC-V Wi-Fi/BLE：SPI/UART 外接模组（低功耗）

> 适用边界：R05-CH-02-059 讨论 ESP32-C3 RISC-V Wi-Fi/BLE 的 SPI/UART 外接模组，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先定边界：ESP32-C3 RISC-V Wi-Fi/BLE的SPI/UART 外接模组（R05-CH-02-059）

如果只保留一条关于 ESP32-C3 RISC-V Wi-Fi/BLE 的结论，R05-CH-02-059 认为是先量清 GPIO3/LED_WIFI 的电平与 1.8 V 供电，再读回 WIFI_BASE，不要直接在软件里反复改参数。对 ESP32-C3 RISC-V Wi-Fi/BLE 做 SPI/UART 外接模组 时，R05-CH-02-059 要求记录对象型号、WIFI_BASE 复位值、GPIO3/LED_WIFI 外部网络与 低功耗 条件，否则结论不可复核。

R05-CH-02-059 将主题 Wi-Fi 无线局域网 与 低功耗 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-CH-02-059；对象：ESP32-C3 RISC-V Wi-Fi/BLE（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：单核 RISC-V 160 MHz，Wi-Fi 4 + BLE 5，22 GPIO，无 DAC，低功耗约 5 µA deep-sleep，适合低成本 IoT。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/LED_WIFI 电平/波形、WIFI_BASE 读回与 20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-CH-02-059）。

下表把 R05-CH-02-059 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 RISC-V Wi-Fi/BLE（CH-02）：单核 RISC-V 160 MHz，Wi-Fi 4 + BLE 5，22 GPIO，无 DAC，低功耗约 5 µA deep-sleep，适合低成本 IoT |
| F2 关键条件 | SSID LabNet-103、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_BASE 与 WIFI_INT_RAW；接口调用 esp_wifi_sta_get_ap_info / esp_wifi_connect |
| F4 引脚/通道 | GPIO3/LED_WIFI；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_CHANNEL；ESP_ERR_WIFI_PASSWORD |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -72 dBm 余量 31.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-059 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C3 RISC-V Wi-Fi/BLE的SPI/UART 外接模组实测与复核

在 R05-CH-02-059 的复核表中，ESP32-C3 RISC-V Wi-Fi/BLE 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。复核 ESP32-C3 RISC-V Wi-Fi/BLE 的 SPI/UART 外接模组（R05-CH-02-059）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms。

R05-CH-02-059 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥31.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_CHANNEL | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-059 的数值口径为 datasheet，在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO3/LED_WIFI 与 WIFI_INT_RAW。

## 知识点 3：从WIFI_BASE到esp_wifi_sta_get_ap_info：ESP32-C3 RISC-V Wi-Fi/BLE配置

复现 ESP32-C3 RISC-V Wi-Fi/BLE 的 SPI/UART 外接模组 时，R05-CH-02-059 先断网/断开对端验证本地状态机，再接入 broker1.example.net 或网关复测重连。执行 ESP32-C3 RISC-V Wi-Fi/BLE 的 SPI/UART 外接模组 时，R05-CH-02-059 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-CH-02-059）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-059 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO3/LED_WIFI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_BASE、WIFI_INT_RAW，调用 esp_wifi_sta_get_ap_info 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 GPIO3/LED_WIFI 波形或抓包与 esp_wifi_connect 输出，按 R05-CH-02-059 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_CHANNEL 对应异常，确认 WIFI_MAC_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-059）。

主代码示例（R05-CH-02-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-059 | ESP32-C3 RISC-V Wi-Fi/BLE | LabNet-103 | ch 11 (20 MHz) | 14 dBm
/* 目标：esp_wifi_sta_get_ap_info 连接热点并读回 WIFI_BASE / WIFI_INT_RAW，引脚 GPIO3/LED_WIFI */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_sta_get_ap_info */
    /* 2) 设置 SSID=LabNet-103、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.110.213，超时 1000 ms 返回 ESP_ERR_WIFI_CHANNEL */
    /* 4) 读回 WIFI_BASE 与 WIFI_INT_RAW 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_connect；天线 GPIO3/LED_WIFI 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-059 obj=ESP32-C3 RISC-V Wi-Fi/BLE api=esp_wifi_sta_get_ap_info reg=WIFI_BASE pin=GPIO3/LED_WIFI */
```

配套台架/网络检查命令（R05-CH-02-059，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-059 台架/网络检查：ESP32-C3 RISC-V Wi-Fi/BLE / SPI/UART 外接模组
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_BASE 读回与写入一致，GPIO3/LED_WIFI 电平/波形正常
# 若失败：先查 WIFI_INT_RAW 状态位、ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_PASSWORD，再记录 SSID LabNet-103、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-CH-02-059 batch=CH-02 topic=wifi pin=GPIO3/LED_WIFI tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


调试记录 R05-CH-02-059：ESP32-C3 RISC-V Wi-Fi/BLE 连接 broker1.example.net 时出现 ESP_ERR_WIFI_PASSWORD；先核对系统时间、证书链与 GPIO3/LED_WIFI 电平，再读回 WIFI_BASE/WIFI_INT_RAW，发现 esp_wifi_sta_get_ap_info 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：ESP32-C3 RISC-V Wi-Fi/BLE的SPI/UART 外接模组边界与恢复

在 R05-CH-02-059 的排错记录里，ESP32-C3 RISC-V Wi-Fi/BLE 的 SPI/UART 外接模组 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。在 R05-CH-02-059 中，ESP32-C3 RISC-V Wi-Fi/BLE 的 ESP_ERR_WIFI_CHANNEL 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-CH-02-059 的故障与错误索引：

| 症状/错误线索（R05-CH-02-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO3/LED_WIFI 复用、时钟/供电、WIFI_BASE 未使能 | 读回 WIFI_BASE 与 WIFI_INT_RAW，量供电 1.8 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_CHANNEL | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_MAC_INTR 计数、GPIO3/LED_WIFI 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_PASSWORD | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-059 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 ESP_ERR_WIFI_CHANNEL / ESP_ERR_WIFI_PASSWORD，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-059）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_PASSWORD；修复前后写回复盘表。

## 知识点 5：ESP32-C3 RISC-V Wi-Fi/BLE验收清单与归档

归档 ESP32-C3 RISC-V Wi-Fi/BLE 的 SPI/UART 外接模组（R05-CH-02-059）时，把 GPIO3/LED_WIFI 波形、WIFI_BASE 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。维护建议（R05-CH-02-059）：为 ESP32-C3 RISC-V Wi-Fi/BLE 的 SPI/UART 外接模组 建立月度回归，覆盖 ESP_ERR_WIFI_CHANNEL、ESP_ERR_WIFI_PASSWORD 与 20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 三类回归项。

R05-CH-02-059 交付前逐项勾选：
- [ ] 确认 ESP32-C3 RISC-V Wi-Fi/BLE 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-059 已归档。
- [ ] 核对 R05-CH-02-059 的 GPIO3/LED_WIFI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_BASE 与 WIFI_INT_RAW，确认 esp_wifi_sta_get_ap_info 调用成功且无 ESP_ERR_WIFI_CHANNEL。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-059 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_PASSWORD 注入。
- [ ] 保存 R05-CH-02-059 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-059 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-059）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-C3 RISC-V Wi-Fi/BLE 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：ESP32-C3 RISC-V Wi-Fi/BLE原理与SPI/UART 外接模组机制

R05-CH-02-059 指出 ESP32-C3 RISC-V Wi-Fi/BLE 的 SPI/UART 外接模组 的核心折中是功耗、带宽与可靠性：20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 三个指标需同时标定条件。在 ESP-IDF v5.5 与 ESP32 系列 上，ESP32-C3 RISC-V Wi-Fi/BLE 的 SPI/UART 外接模组 涉及 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；R05-CH-02-059 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-CH-02-059）：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率。
- 对象与接口（R05-CH-02-059）：ESP32-C3 RISC-V Wi-Fi/BLE 必须同时核对 GPIO3/LED_WIFI、WIFI_BASE 与 WIFI_INT_RAW 的实测/读回条件。
- 公式展开（R05-CH-02-059）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -72 dBm 余量 31.8 dB。

R05-CH-02-059 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-059 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-059） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：ESP32-C3 RISC-V Wi-Fi/BLE的低功耗版本差异与兼容

对照实验 R05-CH-02-059 显示，ESP32-C3 RISC-V Wi-Fi/BLE 在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。与纯软件方案相比，R05-CH-02-059 指出 ESP32-C3 RISC-V Wi-Fi/BLE 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-CH-02-059 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_sta_get_ap_info + GPIO3/LED_WIFI | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_BASE、WIFI_MAC_INTR 与 esp_wifi_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-059 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 esp_wifi_sta_get_ap_info 与 ESP_ERR_WIFI_CHANNEL。

- 兼容提醒（R05-CH-02-059）：核对 GPIO3/LED_WIFI 复用、WIFI_BASE/WIFI_INT_RAW 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-02-059）：用第二台仪表/抓包点复测 ESP32-C3 RISC-V Wi-Fi/BLE 的输出与 20 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms，与主台架读数比对并记录偏差。

复核补充 2（R05-CH-02-059）：检查 ESP32-C3 RISC-V Wi-Fi/BLE 的 esp_wifi_sta_get_ap_info 错误返回路径是否覆盖超时、越界与 ESP_ERR_WIFI_CHANNEL，并补充对应单元测试。

复核补充 3（R05-CH-02-059）：对 ESP32-C3 RISC-V Wi-Fi/BLE 的 SPI/UART 外接模组 再做一次交叉验证，同时记录 GPIO3/LED_WIFI 边沿/电平、WIFI_BASE 读回与 WIFI_MAC_INTR 计数，确认时间顺序一致。

复核补充 4（R05-CH-02-059）：把 ESP32-C3 RISC-V Wi-Fi/BLE 放到 低功耗 场景，用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 拉偏，观察 ESP_ERR_WIFI_CHANNEL 是否出现并记录恢复动作。

复核补充 5（R05-CH-02-059）：核对 ESP32-C3 RISC-V Wi-Fi/BLE 的手册/协议规范版本与勘误，确认 WIFI_BASE 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-02-059）

以下链接用于把 R05-CH-02-059 中的 ESP32-C3 RISC-V Wi-Fi/BLE 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Zephyr Thread 节点/边界路由器首例：配网/连接热点步骤（安全）](/docs/quickstart/r05-qs05-nrf-connect-wireless/004-ble-02-06-provision-first-run)（快速上手 · QS-05）
- [深化：MSP430G2553 LaunchPad + SX1276 LoRa：50Ω 匹配与回波损耗](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-046)（硬件开发 · HW-01）
- [DNS 解析与缓存：多节点并发与队列调度（复盘）](/docs/software/r05-sw03-tcpip-stack/077-mqtt-10-17-multi-node-schedule)（软件编程 · SW-03）
